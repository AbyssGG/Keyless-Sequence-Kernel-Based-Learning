# Dynamic Compression in Recurrent Networks prior-art screen

## Scope and source

This screen examines Pari, Bahlous-Boldi, and Agrawal, “Dynamic Compression in Recurrent
Networks,” arXiv:2608.17896v1 (2026-08-18), [full
text](https://arxiv.org/html/2608.17896v1) and
[record](https://arxiv.org/abs/2608.17896). The primary HTML was inspected for the
recurrent baseline, re-scanning equation, task, memory accounting, and limitations.

## Mechanism relevant to KSKBL

The paper starts with a fixed-size causal recurrent state \(S_t=f_\theta(S_{t-1},x_t)\),
but retains the raw prefix as a lossless record. After a later task \(\tau\) reveals
which information matters, it selects earlier indices \(\mathcal I_\tau\) and applies
the same recurrence to those tokens again:

\[
S_t^+=f_\theta(S_t,x_{\mathcal I_\tau}).
\]

It studies a controlled function-reuse task and a computation–memory tradeoff. The
active recurrent state is fixed-size, but total persistent history storage grows as
\(O(t)\) because the raw prefix is retained; revisited tokens add recurrent work. The
inspected baseline is Gated DeltaNet, whose query-key readout does not meet KSKBL's
strict Keyless criterion as a full core.

## Relation to KSKBL

This is not a KSKBL core or complete-model equivalent. It establishes raw-history
revisiting as a recent way to reduce active-state capacity at additional compute and
total-history-memory cost. KSKBL fixed-history-memory claims must count raw prefixes,
indices, and replay buffers, not only active latent state. Selective re-reading also
conflicts with the no token-addressed retrieval boundary unless a candidate justifies a
different operational definition.

The source defines no Mercer sequence kernel. Its results were not reproduced and are
not evidence about KSKBL performance.

## Review disposition

This is a targeted resource/task screen. No algorithm, code, data, figure, or experiment
result was copied or reproduced. Human review remains pending.
