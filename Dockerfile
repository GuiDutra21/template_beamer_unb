FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    ghostscript \
    fontconfig \
    fonts-lmodern \
    texlive-xetex \
    texlive-latex-recommended \
    texlive-latex-extra \
    texlive-pictures \
    texlive-publishers \
    texlive-lang-portuguese \
    texlive-fonts-recommended \
    && rm -rf /var/lib/apt/lists/* \
    && fc-cache -fv

WORKDIR /home/latex
