# status.clonerd.com 🌐

Oficjalny publiczny pulpit monitoringu dostępności, stanu usług i telemetryki dla całego ekosystemu **Clonerd**.

Specyfikacja OpenAPI: `openapi.yaml` dokumentuje punkty końcowe `/healthz`, `/status` oraz `/status.json`. Stan maszynowy nigdy nie zawiera monitów użytkowników, poświadczeń ani ładunków dostawców AI.

---

## 📅 Roczny Kalendarz Dostępności (GitHub Contribution Style)

Interfejs webowy zawiera siatkę 53 tygodni (365/366 dni roku), prezentującą dostępność każdego dnia w stylu kafelków GitHub:

### Kodowanie Kolorystyczne
- 🟢 **Zielony (`#10b981` / `#21efad`) – 100% Sprawność**: Wszystkie sondy pomyślne, standardowe opóźnienia sieciowe, brak jakichkolwiek zakłóceń w działaniu usług.
- 🟧 **Pomarańczowy (`#f59e0b`) – Przerwy Techniczne**: Planowane okna serwisowe (np. bezprzestojowa aktualizacja jądra systemu Linux), graceful reload procesów Caddy lub degradacje opóźnień u operatorów Tier-1.
- 🟥 **Czerwony (`#ef4444`) – Atak DDoS & Przerwy**: Zmasowane ataki denial-of-service (np. L7 HTTP-Flood, UDP Amplification) lub incydenty o wysokim wpływie, wymagające automatycznej filtracji przez Cloudflare Anycast Edge / WAF.

### Interaktywny Tooltip
Po najechaniu kursorem na dowolny dzień wyświetla się pływający dymek informacyjny z:
- Dokładną datą (np. `12 Mar 2026`).
- Wskaźnikiem procentowym dostępności (np. `🟢 100% Dostępności` lub `🟥 Atak DDoS & Przerwa (89.2%)`).
- Tytułem incydentu, czasem trwania oraz zastosowaną mitygacją.

---

## 🤖 Maszynowe Punkty Telemetryczne

Automatyczne systemy monitorujące i agenci AI mogą konsumować dane w formacie JSON:

- **Endpoint:** `GET /status.json` (lub `/status` z nagłówkiem `Accept: application/json`):
```json
{
  "schema": "wellmanifest.status/v1",
  "status": "operational",
  "checked_at": "2026-09-25T14:00:00Z",
  "overall_message": "Wszystkie usługi operacyjne działają poprawnie",
  "annual_uptime": {
    "year": 2026,
    "uptime_pct": 99.98,
    "days_operational": 358,
    "days_maintenance": 5,
    "days_ddos": 2,
    "incidents": [
      {
        "date": "2026-03-12",
        "type": "ddos",
        "title": "Atak DDoS L7 HTTP-Flood (3.8 Gbps)",
        "duration_min": 14,
        "uptime_pct": 89.2,
        "impact": "Krótkotrwałe opóźnienia i filtracja ruchu brzegowego",
        "resolution": "Aktywacja Cloudflare Magic Transit & reguł rate-limitingu WAF"
      },
      {
        "date": "2026-06-18",
        "type": "warn",
        "title": "Planowane okno serwisowe: aktualizacja jądra Linux na węźle Frankfurt",
        "duration_min": 8,
        "uptime_pct": 99.1,
        "impact": "Przełączenie ruchu na zapasowy standby failover",
        "resolution": "Bezprzestojowa migracja kontenerów"
      }
    ]
  },
  "services": {
    "app": { "status": "operational", "latency_ms": 14 },
    "api": { "status": "operational", "latency_ms": 9 },
    "user": { "status": "operational", "latency_ms": 16 },
    "docs": { "status": "operational", "latency_ms": 6 },
    "mesh": { "status": "operational", "latency_ms": 3 }
  }
}
```

---

## 🧭 Środowiska: `status.local` vs `status.clonerd.com`

- **Lokalnie (`status.local`):**
  - Wykorzystywany do testowania widoków i nowych komponentów telemetrycznych na komputerze dewelopera (kierowany przez wpis w `/etc/hosts` na `127.0.0.1`).
- **Produkcja (`status.clonerd.com`):**
  - Oficjalny punkt styku publicznego pod adresem IP `31.70.143.182` (węzeł Frankfurt) chroniony przez Cloudflare WAF i proxy brzegowe Caddy z TLS Let's Encrypt.
