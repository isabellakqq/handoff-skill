# Onboarding Skill: Billing Platform Migration

Generated: 2026-04-07 UTC  
Role: Incoming Backend Engineer  
Manager: Priya  
Primary Repo: github.com/acme/billing-core

## Mission (First 30 Days)
Understand the system, reduce known risk, and ship safe incremental improvements.

## Current Priorities
- Stabilize invoice generation latency (p95 > 2.5s)
- Finish Stripe webhook retry logic
- Reduce flaky tests in payment reconciliation suite

## System Map
- billing-core service (Python/FastAPI)
- billing-worker queue consumers
- Stripe + internal ledger service

## Known Risks
- Webhook idempotency is inconsistent for partial failures
- Legacy cron job may duplicate invoice reminders

## First-Week Execution Plan
- Run local stack and replay staging webhooks
- Review last 10 incident notes in Notion
- Pair with SRE on queue backpressure dashboard
- Ship one low-risk bug fix to learn deployment path

## Stakeholders
- Priya (manager)
- Dan (staff engineer, webhook owner)
- Mei (SRE)
- Carla (PM)

## Definition of Good Onboarding
- Can run the service locally and debug common failures
- Can explain critical data flow and dependencies
- Has merged at least one low-risk PR
- Knows escalation path for incidents
