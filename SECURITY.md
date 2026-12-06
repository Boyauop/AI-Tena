# Security

## Current security posture

The first milestone is a read-only curriculum browser. It accepts a bounded search string and optional catalog domain filter. It has no login, user records, file upload, AI provider calls, or public curriculum write API. The browser does not receive document contents or private reference material.

This is not yet a production security review or a guarantee of production readiness.

## Handling secrets and reference files

- Keep credentials in environment variables or a secret manager; never commit them.
- `.env` is ignored. Use non-production credentials for local development.
- Do not add textbook PDFs, private source documents, user data, or extracted text to Git.
- Only process reference documents the operator is authorized to use.
- Do not serve raw copyrighted books to students.

## Required before protected features

- Implement authentication, authorization, secure session/token handling, and CSRF protections appropriate to the chosen auth design.
- Restrict administrative document and curriculum actions to authorized roles.
- Enforce upload size/type limits, inspect file content rather than trusting extension/MIME alone, scan files, store outside the web root, and avoid path-based storage access.
- Use private object storage, encryption in transit/at rest, retention/deletion policy, and least-privilege credentials.
- Isolate tenant and learner data; audit privileged actions without logging secrets or sensitive document contents.
- Apply API rate limits, request timeouts, safe error responses, dependency updates, and monitoring.
- Review copyright/licensing, privacy, and medical safety requirements before public deployment.

## Medical safety

AI Tena is health education, not clinical decision support. Future generated content must be grounded in authorized evidence, cite only verified sources, state uncertainty, distinguish guidelines from textbooks, and avoid diagnosing or prescribing for real people. Emergency concerns must direct users to appropriate professional/emergency services.
