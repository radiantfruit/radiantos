Name:           radiantos-creative
Version:        0.2.0
Release:        1%{?dist}
Summary:        RADIANTOS complete default filmmaking, VFX, 3D, screenplay, audio & creative suite
License:        GPL-3.0-or-later
BuildArch:      noarch

# Hard requirements (verified present in Fedora 45 repos)
Requires:       blender
Requires:       kdenlive
Requires:       krita
Requires:       ardour9
Requires:       inkscape
Requires:       mpv
Requires:       ffmpegthumbs
Requires:       kdegraphics-thumbnailers

# Pre-installed RADIANTOS custom creative suite & theme
Requires:       radiantos-artcraft
Requires:       radiantos-theme

# Recommended creative, screenplay, audio & production apps (installed by default when available)
Recommends:     shotcut
Recommends:     gimp
Recommends:     darktable
Recommends:     audacity
Recommends:     qpwgraph
Recommends:     easyeffects
Recommends:     scribus
Recommends:     libreoffice-writer
Recommends:     libreoffice-calc
Recommends:     libreoffice-impress
Recommends:     fountain-cli

%description
Meta-package pre-installing Blender, the complete RADIANTOS ArtCraft suite
(Cadence, Ember, Lamina, Helios, Filigree, Animato, Sonora, Lettera, Rondo),
screenplay/writing, video editing, VFX, photography, audio, and production tools
directly into the OS image so zero post-install importing or internet is required.

%files
