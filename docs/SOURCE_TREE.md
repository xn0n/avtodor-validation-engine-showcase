# Дерево приватной реализации

[К обзору проекта](../README.md) · [Архитектура](ARCHITECTURE.md)

Полное дерево 378 отслеживаемых файлов проверенной приватной копии, сформированное из `git ls-files`. Указаны только относительные пути; содержимое файлов здесь не публикуется. Корневой ярлык `private-implementation/` служит обозначением дерева, а не именем локального каталога.

Эти файлы отсутствуют в публичной витрине. Имена схем, конфигураций, зависимостей и тестов показывают структуру проекта, но не раскрывают их содержимое или результаты запуска. Неотслеживаемые локальные данные, служебный каталог Git и рабочие материалы в список не входят.

```text
private-implementation/
├── app/
│   ├── src/
│   │   ├── components/
│   │   │   ├── assistant/
│   │   │   │   └── AssistantThread.vue
│   │   │   ├── checks/
│   │   │   │   └── CheckSetupDialog.vue
│   │   │   ├── common/
│   │   │   │   ├── ConfirmDialog.vue
│   │   │   │   └── PromptDialog.vue
│   │   │   ├── onboarding/
│   │   │   │   ├── FilesSummary.vue
│   │   │   │   ├── IntakeStatus.vue
│   │   │   │   ├── IntakeUploader.vue
│   │   │   │   └── ProjectDraftCard.vue
│   │   │   ├── shell/
│   │   │   │   └── ProjectSidebar.vue
│   │   │   └── structure/
│   │   │       ├── AddFilesDialog.vue
│   │   │       ├── StructurePanel.vue
│   │   │       └── TrashDialog.vue
│   │   ├── composables/
│   │   │   └── useAppTheme.ts
│   │   ├── content/
│   │   │   └── knowledgeBase.ts
│   │   ├── layouts/
│   │   │   └── AppShell.vue
│   │   ├── router/
│   │   │   └── index.ts
│   │   ├── services/
│   │   │   ├── mock/
│   │   │   │   ├── detect.ts
│   │   │   │   ├── mockApi.ts
│   │   │   │   ├── timing.ts
│   │   │   │   └── tree.ts
│   │   │   ├── index.ts
│   │   │   └── types.ts
│   │   ├── stores/
│   │   │   ├── auth.ts
│   │   │   ├── conversation.ts
│   │   │   ├── documents.ts
│   │   │   ├── projects.ts
│   │   │   ├── settings.ts
│   │   │   └── structure.ts
│   │   ├── styles/
│   │   │   └── app.css
│   │   ├── utils/
│   │   │   ├── files.ts
│   │   │   └── nodes.ts
│   │   ├── views/
│   │   │   ├── DocumentsView.vue
│   │   │   ├── IntakeView.vue
│   │   │   ├── KnowledgeBaseView.vue
│   │   │   ├── LoginView.vue
│   │   │   ├── ProjectView.vue
│   │   │   └── SettingsView.vue
│   │   ├── App.vue
│   │   ├── env.d.ts
│   │   └── main.ts
│   ├── .env.example
│   ├── index.html
│   ├── package-lock.json
│   ├── package.json
│   ├── README.md
│   ├── tsconfig.json
│   └── vite.config.ts
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── assistant.py
│   │   │   ├── checks.py
│   │   │   ├── i18n.py
│   │   │   ├── presets.py
│   │   │   ├── project.py
│   │   │   ├── projects.py
│   │   │   ├── results.py
│   │   │   ├── settings.py
│   │   │   └── standards.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── ai_orchestrator.py
│   │   │   ├── blueprint.py
│   │   │   ├── check_queue.py
│   │   │   ├── checker.py
│   │   │   ├── chunker.py
│   │   │   ├── context_builder.py
│   │   │   ├── critic.py
│   │   │   ├── embeddings.py
│   │   │   ├── evidence_matcher.py
│   │   │   ├── evidence_status.py
│   │   │   ├── extraction.py
│   │   │   ├── final_validation_result.py
│   │   │   ├── hard_rules.py
│   │   │   ├── i18n.py
│   │   │   ├── jobs.py
│   │   │   ├── llm.py
│   │   │   ├── llm_gateway.py
│   │   │   ├── ocr.py
│   │   │   ├── results.py
│   │   │   ├── review_policy.py
│   │   │   ├── run_trace.py
│   │   │   ├── runtime_health.py
│   │   │   ├── settings_store.py
│   │   │   ├── source_metadata.py
│   │   │   ├── sync.py
│   │   │   ├── tool_registry.py
│   │   │   └── validation_delivery.py
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── config.py
│   │   ├── db.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── utils.py
│   ├── scripts/
│   │   ├── bootstrap_database.py
│   │   ├── runtime_acceptance.py
│   │   └── stage2b_knowledge_smoke.py
│   ├── tests/
│   │   ├── test_ai_orchestrator.py
│   │   ├── test_checker_retrieval_integration.py
│   │   ├── test_compliance_issue.py
│   │   ├── test_context_builder.py
│   │   ├── test_critic.py
│   │   ├── test_evidence_matcher.py
│   │   ├── test_evidence_status.py
│   │   ├── test_final_validation_result.py
│   │   ├── test_hard_rules.py
│   │   ├── test_hybrid_retrieval.py
│   │   ├── test_jobs.py
│   │   ├── test_lexical_retrieval.py
│   │   ├── test_llm_gateway.py
│   │   ├── test_page_aware_ingestion.py
│   │   ├── test_review_policy.py
│   │   ├── test_runtime_operations.py
│   │   ├── test_source_ingestion.py
│   │   ├── test_source_metadata.py
│   │   ├── test_standard_chunks.py
│   │   ├── test_tool_registry.py
│   │   └── test_validation_delivery.py
│   └── requirements.txt
├── frontend-danilisssimo/
│   ├── src/
│   │   ├── components/
│   │   │   ├── base/
│   │   │   │   ├── __tests__/
│   │   │   │   │   ├── BaseCheckbox.spec.js
│   │   │   │   │   └── BaseMultiSelect.spec.js
│   │   │   │   ├── BaseAlert.vue
│   │   │   │   ├── BaseBadge.vue
│   │   │   │   ├── BaseButton.vue
│   │   │   │   ├── BaseCheckbox.vue
│   │   │   │   ├── BaseInput.vue
│   │   │   │   ├── BaseMenu.vue
│   │   │   │   ├── BaseModal.vue
│   │   │   │   ├── BaseMultiSelect.vue
│   │   │   │   ├── BaseSegmentedControl.vue
│   │   │   │   ├── BaseSelect.vue
│   │   │   │   ├── BaseSpinner.vue
│   │   │   │   ├── BaseSwitch.vue
│   │   │   │   └── BaseTextarea.vue
│   │   │   ├── common/
│   │   │   │   ├── AvtodorLogo.vue
│   │   │   │   └── FaIcon.vue
│   │   │   ├── features/
│   │   │   │   ├── assistant/
│   │   │   │   │   ├── ChatMessage.vue
│   │   │   │   │   └── TypingIndicator.vue
│   │   │   │   ├── checks/
│   │   │   │   │   ├── CheckDetailPanel.vue
│   │   │   │   │   ├── CheckProgressPanel.vue
│   │   │   │   │   ├── CheckResultsModal.vue
│   │   │   │   │   └── ChecksTable.vue
│   │   │   │   └── issues/
│   │   │   │       └── IssueCard.vue
│   │   │   └── layout/
│   │   │       ├── __tests__/
│   │   │       │   └── AppSidebar.spec.js
│   │   │       ├── AppLayout.vue
│   │   │       └── AppSidebar.vue
│   │   ├── router/
│   │   │   └── index.js
│   │   ├── services/
│   │   │   ├── __tests__/
│   │   │   │   ├── analysisService.spec.js
│   │   │   │   ├── authService.spec.js
│   │   │   │   ├── complianceService.spec.js
│   │   │   │   ├── documentsService.spec.js
│   │   │   │   ├── localizationService.spec.js
│   │   │   │   ├── presetsService.spec.js
│   │   │   │   ├── projectFilesService.spec.js
│   │   │   │   ├── reportsService.spec.js
│   │   │   │   └── settingsService.spec.js
│   │   │   ├── mock/
│   │   │   │   ├── data.js
│   │   │   │   ├── datass.js
│   │   │   │   └── helpers.js
│   │   │   ├── analysisService.js
│   │   │   ├── apiError.js
│   │   │   ├── assistantService.js
│   │   │   ├── authService.js
│   │   │   ├── checksService.js
│   │   │   ├── complianceService.js
│   │   │   ├── documentsService.js
│   │   │   ├── index.js
│   │   │   ├── localizationService.js
│   │   │   ├── presetsService.js
│   │   │   ├── projectFilesService.js
│   │   │   ├── remarksService.js
│   │   │   ├── reportsService.js
│   │   │   └── settingsService.js
│   │   ├── stores/
│   │   │   ├── __tests__/
│   │   │   │   ├── auth.spec.js
│   │   │   │   ├── documents.spec.js
│   │   │   │   ├── localization.spec.js
│   │   │   │   ├── projects.spec.js
│   │   │   │   └── theme.spec.js
│   │   │   ├── assistant.js
│   │   │   ├── auth.js
│   │   │   ├── checks.js
│   │   │   ├── documents.js
│   │   │   ├── localization.js
│   │   │   ├── projects.js
│   │   │   ├── remarks.js
│   │   │   ├── reports.js
│   │   │   ├── session.js
│   │   │   └── theme.js
│   │   ├── styles/
│   │   │   ├── base.css
│   │   │   ├── main.css
│   │   │   └── tokens.css
│   │   ├── types/
│   │   │   └── results.d.ts
│   │   ├── utils/
│   │   │   ├── __tests__/
│   │   │   │   ├── compliancePresentation.spec.js
│   │   │   │   ├── formatters.spec.js
│   │   │   │   ├── issues.spec.js
│   │   │   │   ├── pluralize.spec.js
│   │   │   │   ├── presetSelection.spec.js
│   │   │   │   ├── reportStatus.spec.js
│   │   │   │   └── sourceStaging.spec.js
│   │   │   ├── checks.js
│   │   │   ├── compliancePresentation.js
│   │   │   ├── documentStatus.js
│   │   │   ├── download.js
│   │   │   ├── fileFormats.js
│   │   │   ├── formatters.js
│   │   │   ├── issues.js
│   │   │   ├── pluralize.js
│   │   │   ├── presetSelection.js
│   │   │   ├── reportStatus.js
│   │   │   ├── reportText.js
│   │   │   ├── sourceStaging.js
│   │   │   ├── validationPresentation.js
│   │   │   └── validators.js
│   │   ├── views/
│   │   │   ├── __tests__/
│   │   │   │   └── SettingsView.spec.js
│   │   │   ├── AssistantView.vue
│   │   │   ├── ChecksView.vue
│   │   │   ├── DocumentsView.vue
│   │   │   ├── LoginView.vue
│   │   │   ├── PresetsView.vue
│   │   │   ├── RemarksPreviewView.vue
│   │   │   ├── RemarksView.vue
│   │   │   ├── ReportDetailView.vue
│   │   │   ├── ReportsView.vue
│   │   │   ├── SettingsView.vue
│   │   │   └── SourcesView.vue
│   │   ├── App.vue
│   │   └── main.js
│   ├── index.html
│   ├── jsconfig.json
│   ├── package-lock.json
│   ├── package.json
│   ├── README.md
│   ├── skills-lock.json
│   ├── vite.config.js
│   └── vitest.config.js
├── knowledge-base/
│   ├── src/
│   │   ├── css/
│   │   │   └── custom.css
│   │   └── pages/
│   │       └── index.tsx
│   ├── static/
│   │   └── img/
│   │       ├── favicon.svg
│   │       └── logo.svg
│   ├── .gitignore
│   ├── docusaurus.config.ts
│   ├── package-lock.json
│   ├── package.json
│   └── sidebars.ts
├── st1_embedding_server/
│   ├── .env.example
│   ├── .gitignore
│   ├── docker-compose.yml
│   ├── Dockerfile.cpu
│   ├── Dockerfile.cuda
│   ├── embedding_server.py
│   ├── README.md
│   ├── requirements-cpu.txt
│   └── requirements.txt
├── translations/
│   ├── en.json
│   └── ru.json
├── ui-kit/
│   ├── dev/
│   │   ├── App.vue
│   │   └── main.ts
│   ├── src/
│   │   ├── components/
│   │   │   ├── UiAgentSteps.vue
│   │   │   ├── UiAlert.vue
│   │   │   ├── UiArtifactCard.vue
│   │   │   ├── UiAvatar.vue
│   │   │   ├── UiBadge.vue
│   │   │   ├── UiButton.vue
│   │   │   ├── UiCard.vue
│   │   │   ├── UiChat.vue
│   │   │   ├── UiCheckbox.vue
│   │   │   ├── UiCitation.vue
│   │   │   ├── UiCodeBlock.vue
│   │   │   ├── UiDivider.vue
│   │   │   ├── UiField.vue
│   │   │   ├── UiFileIcon.vue
│   │   │   ├── UiFileTree.vue
│   │   │   ├── UiFindingList.vue
│   │   │   ├── UiIcon.vue
│   │   │   ├── UiInput.vue
│   │   │   ├── UiMenu.vue
│   │   │   ├── UiMessage.vue
│   │   │   ├── UiModal.vue
│   │   │   ├── UiProgress.vue
│   │   │   ├── UiPromptInput.vue
│   │   │   ├── UiReasoning.vue
│   │   │   ├── UiSegmentedControl.vue
│   │   │   ├── UiSelect.vue
│   │   │   ├── UiSkeleton.vue
│   │   │   ├── UiSourceList.vue
│   │   │   ├── UiSpinner.vue
│   │   │   ├── UiStreamingText.vue
│   │   │   ├── UiSuggestions.vue
│   │   │   ├── UiSwitch.vue
│   │   │   ├── UiTable.vue
│   │   │   ├── UiTabs.vue
│   │   │   ├── UiTaskCard.vue
│   │   │   ├── UiTextarea.vue
│   │   │   ├── UiToolCall.vue
│   │   │   ├── UiTooltip.vue
│   │   │   ├── UiTypingIndicator.vue
│   │   │   └── UiUploader.vue
│   │   ├── composables/
│   │   │   ├── useClipboard.ts
│   │   │   ├── useFloating.ts
│   │   │   └── useTheme.ts
│   │   ├── icons/
│   │   │   └── paths.ts
│   │   ├── styles/
│   │   │   ├── base.css
│   │   │   ├── index.css
│   │   │   └── tokens.css
│   │   ├── types/
│   │   │   ├── files.ts
│   │   │   ├── review.ts
│   │   │   └── table.ts
│   │   ├── utils/
│   │   │   ├── format.ts
│   │   │   └── upload.ts
│   │   ├── env.d.ts
│   │   └── index.ts
│   ├── index.html
│   ├── package-lock.json
│   ├── package.json
│   ├── README.md
│   ├── tsconfig.json
│   └── vite.config.ts
├── universal_auth/
│   ├── example/
│   │   └── app.py
│   ├── src/
│   │   └── universal_auth/
│   │       ├── static/
│   │       │   ├── auth.css
│   │       │   └── auth.js
│   │       ├── templates/
│   │       │   ├── admin/
│   │       │   │   ├── audit.html
│   │       │   │   ├── bulk_create.html
│   │       │   │   ├── bulk_result.html
│   │       │   │   ├── password_reset.html
│   │       │   │   ├── sessions.html
│   │       │   │   ├── user_edit.html
│   │       │   │   ├── user_new.html
│   │       │   │   └── users.html
│   │       │   ├── 404.html
│   │       │   ├── api_key_created.html
│   │       │   ├── base.html
│   │       │   ├── change_password.html
│   │       │   ├── login.html
│   │       │   ├── profile.html
│   │       │   ├── recovery_codes.html
│   │       │   ├── setup.html
│   │       │   ├── totp.html
│   │       │   └── totp_enroll.html
│   │       ├── __init__.py
│   │       ├── audit.py
│   │       ├── bulkcreate.py
│   │       ├── config.py
│   │       ├── csrf.py
│   │       ├── db.py
│   │       ├── deps.py
│   │       ├── integration.py
│   │       ├── middleware.py
│   │       ├── migrations.py
│   │       ├── passwords.py
│   │       ├── ratelimit.py
│   │       ├── repo.py
│   │       ├── routes_admin.py
│   │       ├── routes_auth.py
│   │       ├── routes_profile.py
│   │       ├── secret.py
│   │       ├── sessions.py
│   │       ├── templating.py
│   │       ├── tokens.py
│   │       └── totp.py
│   ├── tests/
│   │   ├── conftest.py
│   │   ├── test_admin.py
│   │   ├── test_api_keys.py
│   │   ├── test_bulk.py
│   │   ├── test_csrf.py
│   │   ├── test_gate.py
│   │   ├── test_login.py
│   │   ├── test_ratelimit.py
│   │   ├── test_repo.py
│   │   ├── test_setup.py
│   │   └── test_totp.py
│   ├── .gitignore
│   ├── pyproject.toml
│   └── README.md
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
└── README.md
```
