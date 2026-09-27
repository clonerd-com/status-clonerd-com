# Ticket 012: Dynamiczna prezentacja stanu macierzy noVNC i telemetrycznych paragonow Koru

- **ID**: ticket-012
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-27

## Goal and scope

Wdrożenie w interfejsie status.clonerd.com dynamicznej prezentacji stanu autonomicznego samoleczenia klastra, niezmiennych paragonów Paxlet/Koru oraz kafelków macierzy węzłów noVNC (sloty 6081-6086) z zachowaniem responsywnego designu i odświeżania na żywo.

## Acceptance criteria

- [x] AC-01: Dodano sekcję kafelków macierzy węzłów noVNC dla portów 6081-6086 wraz ze wskaźnikami statusu i rolami.
- [x] AC-02: Dodano sekcję autonomicznego samoleczenia z prezentacją skrótu ostatniego paragonu, sumarycznej liczby paragonów i celów.
- [x] AC-03: Zaktualizowano status.json oraz public/status.json z danymi telemetrii autonomous_healing.
- [x] AC-04: Weryfikacja governance-check.sh kończy się wynikiem GOV-PASS.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
