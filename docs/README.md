---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "status_docs_index",
  "kind": "information",
  "version": 1,
  "title": "Katalog Dokumentacji Portalu Monitoringu Dostępności (status.clonerd.com)",
  "status": "accepted",
  "owner": "clonerd-com/status-clonerd-com",
  "scope": "repository",
  "updated": "2026-09-25",
  "source_revision": "6eafbad512d2bb4e8f04f259e6db964486d1e973",
  "priority": "P2",
  "evidence": ["openapi.yaml", "README.md", "src/index.html"]
}
---

# Katalog Dokumentacji status.clonerd.com

<!-- docs:section summary -->
## Cel i rezultat

Repozytorium `status.clonerd.com` dostarcza publiczny, niezależny portal monitoringu dostępności, stanu usług i telemetryki dla całego ekosystemu Clonerd. Prezentuje stan operacyjny mikroserwisów w czasie rzeczywistym, udostępnia maszynowe punkty telemetryczne JSON dla agentów i systemów monitorujących, oraz wizualizuje roczną historię dostępności w postaci 53-tygodniowego kalendarza GitHub-style z oznaczeniem incydentów i ataków DDoS. Wszystkie dokumenty w niniejszym katalogu są zgodne ze standardem `wellmanifest/docs` (Compact Profile v2, DOCS-009).

<!-- docs:section details -->
## Zakres i rozwiązanie

### Spis dokumentów

1. [Roczny Kalendarz Dostępności i Wskaźniki DDoS](FEATURE/ANNUAL_UPTIME_CALENDAR.md) (`docs/FEATURE/ANNUAL_UPTIME_CALENDAR.md`):
   - 53-tygodniowa siatka dni roku (365/366 kafelków) w stylu wkładu GitHub.
   - Trzystopniowy model barwny: Zielony (100% sprawność), Pomarańczowy (okna serwisowe / degradacja), Czerwony (ataki DDoS i przerwy).
   - Pływające dymki interaktywne (tooltipy) z precyzyjną analityką każdego dnia.
   - Maszynowy kontrakt JSON `GET /status.json` (`wellmanifest.status/v1`).
   - Separacja środowisk: `status.local` (testy lokalne) vs `status.clonerd.com` (produkcja).

2. [Architektura Sond Telemetrycznych i Monitoringu SLA](ARCHITECTURE/TELEMETRY_AND_PROBES.md) (`docs/ARCHITECTURE/TELEMETRY_AND_PROBES.md`):
   - Architektura sondowania mikroserwisów (`app`, `api`, `user`, `docs`, `mesh`, `proxy`).
   - Odporność na awarie: statyczny fallback, brak zależności od baz danych produkcyjnych w krytycznej ścieżce.
   - Pomiary opóźnień (latency RTT) i obliczanie dostępności SLA.
   - Integracja z brzegowym proxy Caddy oraz Cloudflare WAF.

<!-- docs:section validation -->
## Weryfikacja

1. Zgodność ze specyfikacją OpenAPI:
   ```bash
   npx @redocly/cli lint openapi.yaml
   ```
2. Walidacja formatu governance i testy statyczne:
   ```bash
   ./project/governance-check.sh
   ```
3. Test odpowiedzi maszynowej:
   ```bash
   curl -s http://127.0.0.1:8787/status.json | jq .status
   ```

<!-- docs:section risks -->
## Ryzyka i następny krok

- **Ryzyko:** Niedostępność portalu statusowego podczas awarii głównego klastra aplikacji.
- **Mitygacja:** Dystrybucja statycznego buildu z buforowaniem brzegowym Cloudflare Edge Cache.
- **Następny krok:** Wdrożenie sond zewnętrznych z niezależnych geolokalizacji.
