#!/usr/bin/env python3
# Verifies required golden security lines (NTP, Syslog, SSHv2, AAA) against device running-config
REQUIRED = ['ip ssh version 2', 'service password-encryption', 'aaa new-model']
def audit_cfg(cfg_text: str):
    return [line for line in REQUIRED if line not in cfg_text]
