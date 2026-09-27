# Ticket 016: [INCIDENT-DB] Automatyczny generator historii incydentow i obliczania wskaznika SLA z danych API

- **ID**: ticket-016
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-27

## Goal and scope

Zastąpienie statycznej tabeli incydentów dynamicznym odczytem zdarzeń przestojów z backendu `/v1/status/incidents`, automatycznym generatorem historii incydentów i deterministycznym kalkulatorem wskaźnika SLA z danych API/paragonów.

## Acceptance criteria

- [x] AC-01: Dodanie skryptu generatora `scripts/generate-incidents.py` przetwarzającego zdarzenia awarii i paragonów do bazy incydentów z obliczaniem SLA.
- [x] AC-02: Dynamiczne obliczanie wskaźnika SLA uptime (%) na podstawie łącznego czasu trwania przerw w minutach.
- [x] AC-03: Rozbudowa `index.html` o dynamiczny widok historii incydentów zasilany z API `/v1/status/incidents` z fallbackiem na `status.json`.
- [x] AC-04: Rozszerzenie specyfikacji `openapi.yaml` o endpoint `/v1/status/incidents` i schematy SLA.
- [x] AC-05: Testy jednostkowe i integracyjne weryfikujące obliczenia SLA, generator incydentów i rendering UI.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
