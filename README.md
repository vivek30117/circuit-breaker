# Circuit Breaker — Failure Isolation for Resilient Systems

A reliability-focused backend component that prevents cascading failures by detecting repeated errors, halting unstable operations, and enabling controlled recovery. This project models the Circuit Breaker pattern used in distributed systems, API gateways, and microservices.

---

## Overview

In distributed systems, repeated failures from an unstable dependency can propagate and destabilize the entire system. The Circuit Breaker pattern protects services by stopping requests to failing components and allowing recovery after a cooldown period.

This implementation demonstrates a simple and accurate circuit state machine with failure detection and controlled recovery.

---

## Circuit States

### CLOSED — Normal Operation
- Requests are allowed to execute
- Failures are monitored
- If failures exceed threshold → circuit moves to OPEN

### OPEN — Failure Isolation
- Requests are blocked immediately
- Prevents cascading failures
- After cooldown → circuit moves to HALF-OPEN

### HALF-OPEN — Recovery Test
- Limited test request is allowed
- If success → circuit returns to CLOSED
- If failure → circuit moves back to OPEN

---

## Request Flow

<img width="361" height="211" alt="image" src="https://github.com/user-attachments/assets/514f7d3f-41ca-4b97-ad12-58ce23a7acb7" />
