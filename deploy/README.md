# Deploy — serviço systemd

Arquivos de configuração do serviço `flask_app` (o servidor Flask que expõe o
`/webhook` e dispara o `BaixaTudo`). Versionados aqui para não se perderem em
uma reinstalação do servidor.

| Arquivo | Vai para |
|---|---|
| `flask_app.service` | `/etc/systemd/system/flask_app.service` |
| `flask_app.service.d/override.conf` | `/etc/systemd/system/flask_app.service.d/override.conf` |

O `override.conf` define `PYTHONUNBUFFERED=1`, sem o qual os `print()` (incluindo
a mensagem/toast que o site LAKS retorna) ficam presos no buffer e **não aparecem
no journal**. Ele também é o lugar para definir `LAKS_URL` (URL base do site
LAKS) caso seja preciso apontar o serviço para outro ambiente sem mexer no código.

## Aplicar no servidor

```bash
# a partir da raiz do projeto (/root/automations/cadastro_laks)
sudo cp deploy/flask_app.service /etc/systemd/system/flask_app.service
sudo mkdir -p /etc/systemd/system/flask_app.service.d
sudo cp deploy/flask_app.service.d/override.conf /etc/systemd/system/flask_app.service.d/override.conf

sudo systemctl daemon-reload
sudo systemctl restart flask_app
sudo systemctl enable flask_app   # inicia junto com o boot

# conferir
systemctl status flask_app
systemctl show flask_app -p Environment    # deve mostrar PYTHONUNBUFFERED=1
```

## Acompanhar os logs

```bash
journalctl -u flask_app -f
```
