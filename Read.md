# 🍕 Pizza MCP Agent System

## Overview
This project demonstrates how traditional REST APIs can be transformed into
AI-friendly tools using the **Model Context Protocol (MCP)**.  
It showcases **agent-to-agent (A2A) communication** through a real-world pizza
ordering and delivery scheduling workflow.

The system consists of:
- A FastAPI-based MCP Server
- An Ordering Agent
- A Scheduling Agent

---

## Problem Statement
As AI agents become the primary interface for users, traditional web-based APIs
are no longer sufficient. AI systems require structured context and discoverable
tools.

This project solves the problem by:
- Automatically converting OpenAPI specifications into MCP-compatible tools
- Enabling AI agents to place orders and coordinate tasks autonomously

---
## Architecture Overview

User
↓
Ordering Agent
↓
MCP Server (FastAPI)
↓
Scheduling Agent

## How It Works
1. FastAPI exposes pizza ordering APIs
2. OpenAPI specification is generated automatically
3. OpenAPI spec is converted into MCP tool definitions
4. Ordering Agent places an order using MCP endpoints
5. Scheduling Agent receives order details and schedules delivery