ARG BASE=archlinux:base
FROM $BASE

# CachyOS sets -march=native, which would tie published packages to the build machine.
# Keep tools shared by all Arch builds here. Recipe-specific tools belong in makedepends.
RUN pacman -Syu --needed --noconfirm base-devel git namcap \
    && rm -f /var/cache/pacman/pkg/* \
    && useradd --create-home builder \
    && printf 'builder ALL=(root) NOPASSWD: /usr/bin/pacman\n' > /etc/sudoers.d/builder \
    && chmod 0440 /etc/sudoers.d/builder \
    && printf '\nOPTIONS+=(!debug)\n' >> /etc/makepkg.conf \
    && sed -i 's/-march=native/-march=x86-64 -mtune=generic/; s/ -C target-cpu=native//' \
        /etc/makepkg.conf /etc/makepkg.conf.d/*.conf \
    && mkdir /build /output

COPY build /usr/local/bin/build-package
WORKDIR /build
ENTRYPOINT ["/bin/bash", "/usr/local/bin/build-package"]
