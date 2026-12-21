"""Direct HIP runtime checks independent of PyTorch backend selection."""

from __future__ import annotations

import ctypes
import ctypes.util
import os
from typing import Any

import pytest


def _library_names() -> tuple[str, ...]:
    """Return likely shared-library names for the HIP runtime."""
    if os.name == "nt":
        return ("amdhip64.dll",)

    discovered = ctypes.util.find_library("amdhip64")
    candidates = [discovered, "libamdhip64.so", "libamdhip64.so.6"]
    return tuple(dict.fromkeys(name for name in candidates if name))


def _load_runtime() -> Any:
    """Load HIP or skip when this host has no HIP runtime library."""
    loader = getattr(ctypes, "WinDLL", ctypes.CDLL)
    failures: list[str] = []
    for library_name in _library_names():
        try:
            return loader(library_name)
        except OSError as error:
            failures.append(f"{library_name}: {error}")

    return pytest.skip("HIP runtime is unavailable: " + "; ".join(failures))


def _bind(
    runtime: Any,
    name: str,
    argument_types: list[Any],
) -> Any:
    """Bind a HIP C API function with the required ctypes signature."""
    try:
        function = getattr(runtime, name)
    except AttributeError:
        pytest.skip(f"HIP runtime does not export {name}.")
    function.restype = ctypes.c_int
    function.argtypes = argument_types
    return function


def _error_text(runtime: Any, error_code: int) -> str:
    """Return the runtime's description for a HIP error code."""
    try:
        get_error_string = runtime.hipGetErrorString
    except AttributeError:
        return f"HIP error {error_code}"
    get_error_string.restype = ctypes.c_char_p
    get_error_string.argtypes = [ctypes.c_int]
    description = get_error_string(error_code)
    if description is None:
        return f"HIP error {error_code}"
    return description.decode(errors="replace")


def _assert_success(runtime: Any, operation: str, error_code: int) -> None:
    """Fail with the HIP runtime's error description when an API call fails."""
    assert error_code == 0, f"{operation}: {_error_text(runtime, error_code)}"


def test_hip_runtime_enumerates_and_operates_on_device_memory() -> None:
    """Check device discovery, allocation, copies, and device-side memset."""
    runtime = _load_runtime()
    get_device_count = _bind(
        runtime,
        "hipGetDeviceCount",
        [ctypes.POINTER(ctypes.c_int)],
    )
    count = ctypes.c_int()
    error_code = get_device_count(ctypes.byref(count))
    if error_code != 0:
        pytest.skip(
            "HIP runtime cannot enumerate a supported device: "
            + _error_text(runtime, error_code)
        )
    if count.value < 1:
        pytest.skip("HIP runtime reports no available devices.")

    get_device_name = _bind(
        runtime,
        "hipDeviceGetName",
        [ctypes.POINTER(ctypes.c_char), ctypes.c_int, ctypes.c_int],
    )
    device_name = ctypes.create_string_buffer(256)
    _assert_success(
        runtime,
        "hipDeviceGetName",
        get_device_name(device_name, len(device_name), 0),
    )
    assert device_name.value

    hip_api = {
        "malloc": _bind(
            runtime,
            "hipMalloc",
            [ctypes.POINTER(ctypes.c_void_p), ctypes.c_size_t],
        ),
        "free": _bind(runtime, "hipFree", [ctypes.c_void_p]),
        "memcpy": _bind(
            runtime,
            "hipMemcpy",
            [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int],
        ),
        "memset": _bind(
            runtime,
            "hipMemset",
            [ctypes.c_void_p, ctypes.c_int, ctypes.c_size_t],
        ),
        "synchronize": _bind(runtime, "hipDeviceSynchronize", []),
    }

    size = 4 * 1024 * 1024
    payload = bytes((index * 37 + 11) & 0xFF for index in range(size))
    host_source = ctypes.create_string_buffer(payload, size)
    host_result = ctypes.create_string_buffer(size)
    device_pointer = ctypes.c_void_p()
    _assert_success(
        runtime,
        "hipMalloc",
        hip_api["malloc"](ctypes.byref(device_pointer), size),
    )

    try:
        _assert_success(
            runtime,
            "hipMemcpy host to device",
            hip_api["memcpy"](
                device_pointer,
                ctypes.cast(host_source, ctypes.c_void_p),
                size,
                1,
            ),
        )
        _assert_success(
            runtime,
            "hipMemcpy device to host",
            hip_api["memcpy"](
                ctypes.cast(host_result, ctypes.c_void_p),
                device_pointer,
                size,
                2,
            ),
        )
        assert host_result.raw == payload

        _assert_success(
            runtime,
            "hipMemset",
            hip_api["memset"](device_pointer, 0xA5, size),
        )
        _assert_success(
            runtime,
            "hipMemcpy memset result to host",
            hip_api["memcpy"](
                ctypes.cast(host_result, ctypes.c_void_p),
                device_pointer,
                size,
                2,
            ),
        )
        _assert_success(
            runtime,
            "hipDeviceSynchronize",
            hip_api["synchronize"](),
        )
        assert host_result.raw == bytes([0xA5]) * size
    finally:
        _assert_success(runtime, "hipFree", hip_api["free"](device_pointer))
