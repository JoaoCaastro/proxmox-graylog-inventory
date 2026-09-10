
---

## `graylog/notifications/telegram.md`

```md
# Telegram Notifications - Proxmox Backup

Este documento descreve as notificações HTTP utilizadas pelo Graylog para envio de eventos de backup ao Telegram.

## Tipo

As notificações são configuradas no Graylog como:

```text
Custom HTTP Notification


## Body Template - SUCCESS
</> JSON
{
  "chat_id": "<CHAT_ID>",
  "parse_mode": "HTML",
  "text": "${if backlog}<b>✅ Backup Concluído:</b> 

  ${foreach backlog message}<b>Recurso:</b> ${message.fields.resource_ref} 
  <b>Tipo:</b> ${message.fields.resource_type}
  <b>Nome:</b> ${message.fields.vm_name}
  <b>PBS:</b> ${message.fields.pbs_name}
  <b>Status:</b> ${message.fields.backup_status}
  ${end}
  ${else}Sem mensagens no backlog!
  ${end}"
}

## Body Template - FAILURE
</> JSON
{
  "chat_id": "<CHAT_ID>",
  "parse_mode": "HTML",
  "text": "${if backlog}<b>❌ Backup Falhou:</b> 

  ${foreach backlog message}<b>Recurso:</b> ${message.fields.resource_ref} 
  <b>Tipo:</b> ${message.fields.resource_type}
  <b>Nome:</b> ${message.fields.vm_name}
  <b>PBS:</b> ${message.fields.pbs_name}
  <b>Status:</b> ${message.fields.backup_status}
  ${end}
  ${else}Sem mensagens no backlog!
  ${end}"
}