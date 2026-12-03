# Advent of Code

DAYS := 01 02 03 04 05 06 07 08 09 10 11 12

all: $(addprefix day,$(DAYS))

define DAY_template
day$(1):
	@[ -s src/day$(1)/real.data ] && \
		PYTHONPATH=src python3 src/day$(1)/puzzle$(1).py || true

.PHONY: day$(1)
endef

$(foreach day,$(DAYS),$(eval $(call DAY_template,$(day))))
