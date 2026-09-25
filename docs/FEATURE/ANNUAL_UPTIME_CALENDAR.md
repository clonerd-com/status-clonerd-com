---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "annual_uptime_calendar_feature",
  "kind": "feature",
  "version": 1,
  "title": "Roczny Kalendarz Dostępności (GitHub-Style) i Wskaźniki Incydentów DDoS",
  "status": "accepted",
  "owner": "clonerd-com/status-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "6eafbad512d2bb4e8f04f259e6db964486d1e973",
  "priority": "P2",
  "evidence": ["openapi.yaml", "README.md", "src/index.html"]
}
---

# Roczny Kalendarz Dostępności (GitHub-Style) i Wskaźniki Incydentów DDoS

<!-- docs:section summary -->
## Cel i rezultat

Wdrożenie rocznego kalendarza dostępności w układzie 53 tygodni (odpowiadającego stylowi repozytoriów GitHub), prezentującego stan operacyjny każdego dnia w roku. Zapewnia natychmiastową, wizualną ocenę ciągłości działania platformy, jednoznacznie rozróżniając 100% sprawność, okna serwisowe oraz ataki denial-of-service (DDoS). Dostarcza również maszynowy punkt integracji telemetrycznej JSON dla agentów autonomicznych.

<!-- docs:section details -->
## Zakres i rozwiązanie

### 1. Wizualizacja Kalendarza Rocznego

Pulpit dostępności generuje dynamiczną siatkę kafelków dni roku:
- Układ: 53 kolumny tygodniowe po 7 wierszy dniowych (poniedziałek - niedziela).
- Każdy kafelek reprezentuje podsumowanie telemetryczne 24 godzin.

#### Semantyka Kolorystyczna:
- 🟢 **Zielony (`#10b981` / `#21efad`) – 100% Sprawność**: Wszystkie sondy pomyślne, nominalne czasy RTT, brak degradacji usług.
- 🟧 **Pomarańczowy (`#f59e0b`) – Przerwy Techniczne i Okna Serwisowe**: Zaplanowane prace konserwacyjne, bezprzestojowa aktualizacja jądra systemu Linux lub przełączenia awaryjne standby failover.
- 🟥 **Czerwony (`#ef4444`) – Atak DDoS & Przerwy**: Ataki wolumetryczne i aplikacyjne (L7 HTTP-Flood, UDP Amplification) lub incydenty o krytycznym wpływie, aktywujące automatyczną filtrację Cloudflare Anycast WAF.

### 2. Interaktywny Tooltip

Każdy kafelek kalendarza reaguje na zdarzenia najechania kursorem (hover):
- Prezentuje datę sformatowaną lokalnie (np. `12 Mar 2026`).
- Wskaźnik procentowy SLA (np. `99.98%`).
- Typ incydentu, łączny czas trwania w minutach, opis wpływu oraz podjęte działania naprawcze.

### 3. Maszynowy Schemat Telemetryczny (`GET /status.json`)

Punkt końcowy zwraca znormalizowany obiekt JSON (`schema: wellmanifest.status/v1`):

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
        "title": "Planowane okno serwisowe: aktualizacja jądra Linux na węźle produkcyjnym",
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

### 4. Separacja Domenowa i Środowiskowa

- **Środowisko Lokalne (`status.local`):**
  - Obsługiwane na porcie deweloperskim, służy do testowania komponentów UI i kalendarza bez dotykania infrastruktury produkcyjnej.
- **Środowisko Produkcyjne (`status.clonerd.com`):**
  - Działa pod publicznym adresem VPS w Hiszpanii (`31.70.143.182`), zoptymalizowany pod kątem buforowania brzegowego Cloudflare Edge.

<!-- docs:section validation -->
## Weryfikacja

1. Sprawdzenie poprawności schematu OpenAPI:
   ```bash
   npx @redocly/cli lint openapi.yaml
   ```
2. Walidacja formatu odpowiedzi JSON:
   ```bash
   curl -s http://127.0.0.1:8787/status.json | jq .annual_uptime
   ```
3. Test renderowania w przeglądarce:
   - Weryfikacja stylów CSS dla klas `.day-green`, `.day-warn`, `.day-ddos`.

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Nieprawidłowa strefa czasowa przy grupowaniu zdarzeń dziennych.
- **Mitygacja:** Wszystkie daty w `annual_uptime.incidents` są znormalizowane do standardu ISO 8601 UTC (`YYYY-MM-DD`).
- **Następny krok:** Dodanie możliwości filtrowania incydentów według konkretnych komponentów infrastruktury.
