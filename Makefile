VERSION ?= 0.1.0
ARCH ?= aarch64
VM_HOST ?= cineos@192.168.64.4
VM_DIR ?= ~/CineOS
SHELL := /bin/bash
.SHELLFLAGS := -o pipefail -c
LOCAL_REPO := $(CURDIR)/repo/$(ARCH)
OUT_DIR := $(CURDIR)/out
LOG_DIR := $(OUT_DIR)/logs
ISO_NAME := RADIANTOS-$(VERSION)-$(ARCH).iso

.PHONY: all env rpms repo iso test-boot test-install screenshots clean

all: iso

$(LOG_DIR):
	@mkdir -p $(LOG_DIR) $(OUT_DIR) $(LOCAL_REPO)

env: $(LOG_DIR)
	@echo "=== Checking host & VM build environment (ARCH=$(ARCH)) ===" | tee $(LOG_DIR)/env.log
	@uname -a | tee -a $(LOG_DIR)/env.log
	@command -v qemu-system-$(ARCH) || echo "WARNING: qemu-system-$(ARCH) not found on host (see docs/BUILD_ENV.md)" | tee -a $(LOG_DIR)/env.log
	@ssh -o BatchMode=yes -o ConnectTimeout=5 $(VM_HOST) "uname -m && cat /etc/os-release | grep PRETTY_NAME" | tee -a $(LOG_DIR)/env.log || echo "WARNING: Build VM $(VM_HOST) unreachable" | tee -a $(LOG_DIR)/env.log

rpms: $(LOG_DIR)
	@./scripts/build-rpms.sh $(ARCH) 2>&1 | tee $(LOG_DIR)/rpms-$(ARCH).log

repo: rpms
	@./scripts/build-repo.sh $(ARCH) 2>&1 | tee $(LOG_DIR)/repo-$(ARCH).log

iso: repo
	@./scripts/build-iso.sh $(ARCH) $(VERSION) 2>&1 | tee $(LOG_DIR)/iso-$(ARCH).log

test-boot: $(LOG_DIR)
	@./scripts/test/test-boot.sh $(ARCH) $(OUT_DIR)/$(ISO_NAME) 2>&1 | tee $(LOG_DIR)/test-boot-$(ARCH).log

test-install: $(LOG_DIR)
	@./scripts/test/test-install.sh $(ARCH) $(OUT_DIR)/$(ISO_NAME) 2>&1 | tee $(LOG_DIR)/test-install-$(ARCH).log

screenshots:
	@./scripts/audit-consistency.sh 2>&1 | tee $(LOG_DIR)/screenshots.log

clean:
	@rm -rf $(OUT_DIR) repo/
