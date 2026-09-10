# Graylog Event Definitions - Proxmox Backup

Este diretório documenta as Event Definitions utilizadas no fluxo de monitoramento de backups do Proxmox Backup Server.

## Objetivo

As Event Definitions são responsáveis por identificar o resultado final dos backups após o processamento e normalização realizados pelas pipelines do Graylog.

A lógica de identificação do tipo de recurso, PBS, nome da VM/CT e status do backup não deve ser implementada diretamente nas Event Definitions.

Essas informações devem ser produzidas previamente pela pipeline `PBS - Backup Processing`.

## Campos esperados

Após o processamento da pipeline, as mensagens devem conter os seguintes campos:

| Campo | Descrição | Exemplo |
|---|---|---|
| `pbs_name` | PBS responsável pelo backup | `pbs03-xturbo` |
| `resource_ref` | Identificador normalizado do recurso | `vm-1099` |
| `resource_type` | Tipo do recurso | `VM` ou `CT` |
| `vm_lookup_key` | Chave utilizada na Lookup Table | `pbs03-xturbo:vm-1099` |
| `vm_name` | Nome obtido através da Lookup Table | `HUBSOFT-ERP` |
| `vm_lookup_status` | Resultado do lookup | `FOUND` ou `NOT_FOUND` |
| `taskstatus` | Status original extraído do PBS | `OK` |
| `backup_status` | Status normalizado | `SUCCESS` ou `FAILED` |

---

# Event Definitions

## 1. Backup Success

**Name**

`backup-proxmox-success`

**Purpose**

Gerar um evento sempre que um backup for concluído com sucesso.

**Stream**

`proxmox-backup-server`

**Search Query**

```text
backup_status:SUCCESS