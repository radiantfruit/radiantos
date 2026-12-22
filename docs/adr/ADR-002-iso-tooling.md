# ADR-002: Live ISO Tooling (livemedia-creator + Kickstart vs Kiwi)

- **Status**: Accepted (subject to Fedora 45 verification in M1)
- **Context**: Fedora Linux provides two primary paths for remix Live ISOs: `livemedia-creator` (Lorax + Anaconda `--make-iso --no-virt` with Kickstart) and `kiwi-ng` (used by newer Fedora spins).
- **Decision**: Use **Kickstart + `livemedia-creator --no-virt --make-iso`** as the primary in-repo ISO composition pipeline (`os/base/radiantos-live-<arch>.ks`), composed from Fedora 45 repositories plus the local RPM repository (`repo/`). `lorax` (`45.4-1.fc45`), `lorax-lmc-novirt`, and `pykickstart` (`3.77-1.fc45`) are verified available and functional on Fedora 45.
- **Consequences**: Single Kickstart template parameterized by architecture (`aarch64` and `x86_64`), direct support for Anaconda live installation to Btrfs, and reproducible builds inside Fedora Linux or privileged Fedora containers.
