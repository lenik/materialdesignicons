PKGDATADIR ?= /usr/share/icons-materialdesignicons
DESTDIR ?=

# orig/ is upstream MaterialDesign-SVG (git); PNG assets are generated into data/
all: data/png

data/png: orig/svg
	svg2assets -o data/png -d orig/svg/*

install: install-svg install-png install-launcher

install-svg:
	install -d $(DESTDIR)$(PKGDATADIR)/svg
	install -m 644 orig/svg/*.svg $(DESTDIR)$(PKGDATADIR)/svg/

install-png:
	install -d $(DESTDIR)$(PKGDATADIR)/png/16x16
	install -d $(DESTDIR)$(PKGDATADIR)/png/24x24
	install -d $(DESTDIR)$(PKGDATADIR)/png/48x48
	install -d $(DESTDIR)$(PKGDATADIR)/png/64x64
	install -d $(DESTDIR)$(PKGDATADIR)/png/128x128
	install -d $(DESTDIR)$(PKGDATADIR)/png/256x256
	install -m 644 data/png/16x16/*.png $(DESTDIR)$(PKGDATADIR)/png/16x16/
	install -m 644 data/png/24x24/*.png $(DESTDIR)$(PKGDATADIR)/png/24x24/
	install -m 644 data/png/48x48/*.png $(DESTDIR)$(PKGDATADIR)/png/48x48/
	install -m 644 data/png/64x64/*.png $(DESTDIR)$(PKGDATADIR)/png/64x64/
	install -m 644 data/png/128x128/*.png $(DESTDIR)$(PKGDATADIR)/png/128x128/
	install -m 644 data/png/256x256/*.png $(DESTDIR)$(PKGDATADIR)/png/256x256/

install-launcher:
	install -d $(DESTDIR)/usr/bin
	install -m 755 bin/icons-materialdesignicons $(DESTDIR)/usr/bin/

.PHONY: all data/png install install-svg install-png install-launcher
