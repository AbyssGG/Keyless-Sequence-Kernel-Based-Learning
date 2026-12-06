# Protocol: TG-C07 accelerator input and mask behavior

## Frozen cases

Run the documented validation contract on CUDA and XPU for each supported
core and classifier. Check invalid input rank and width, integer-valued core
increments, invalid mask rank/shape/device/dtype, state shape/device/dtype,
empty batch, and empty chunks. Each invalid case must raise the documented
`ValueError` or `TypeError`; record the exact exception and message. Compare
valid masked prefixes with compact unmasked references using the same seeded
inputs. Use float32 and seed 20261213.

## Acceptance

All invalid cases must fail clearly and all valid masked/unmasked outputs and
states must match `rtol=5e-4, atol=5e-5`. Unsupported cases are SKIP only if
the specific interface is absent and that absence is documented. Unexpected
success or a wrong exception is FAIL.

