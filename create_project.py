from pathlib import Path

project = {
    "enterprise-knowledge-assistant": {
        "backend": {
            "app": {
                "api": [
                    "auth.py",
                    "users.py",
                    "chat.py",
                    "documents.py",
                    "admin.py",
                    "health.py"
                ],
                "core": [
                    "config.py",
                    "database.py",
                    "security.py",
                    "logging.py",
                    "constants.py"
                ],
                "models": [
                    "user.py",
                    "document.py",
                    "chat.py",
                    "feedback.py",
                    "audit_log.py"
                ],
                "schemas": [
                    "auth.py",
                    "user.py",
                    "document.py",
                    "chat.py",
                    "feedback.py"
                ],
                "services": [
                    "auth_service.py",
                    "user_service.py",
                    "chat_service.py",
                    "document_service.py",
                    "admin_service.py",
                    "analytics_service.py"
                ],
                "rag": {
                    "loaders": [
                        "pdf_loader.py",
                        "docx_loader.py",
                        "txt_loader.py",
                        "markdown_loader.py"
                    ],
                    "preprocessing": [
                        "cleaner.py",
                        "metadata.py",
                        "validator.py"
                    ],
                    "chunking": [
                        "chunker.py"
                    ],
                    "embeddings": [
                        "embedding_model.py"
                    ],
                    "vectordb": [
                        "chroma_manager.py"
                    ],
                    "retrieval": [
                        "retriever.py"
                    ],
                    "prompts": [
                        "prompt_templates.py"
                    ],
                    "llm": [
                        "groq_client.py"
                    ],
                    "__files__": [
                        "pipeline.py"
                    ]
                },
                "middleware": [
                    "auth.py",
                    "role_guard.py",
                    "request_logger.py"
                ],
                "utils": [
                    "helpers.py",
                    "file_utils.py",
                    "response.py",
                    "exceptions.py"
                ],
                "uploads": [],
                "static": [],
                "__files__": [
                    "main.py"
                ]
            },
            "tests": {
                "unit": [],
                "integration": [],
                "api": []
            },
            "alembic": [],
            "__files__": [
                "requirements.txt",
                ".env",
                "Dockerfile"
            ]
        },
        "frontend": {
            "public": [],
            "src": {
                "assets": [],
                "components": {
                    "common": [],
                    "chat": [],
                    "auth": [],
                    "admin": [],
                    "dashboard": [],
                    "layout": []
                },
                "pages": [
                    "Login.jsx",
                    "Dashboard.jsx",
                    "Chat.jsx",
                    "Documents.jsx",
                    "Admin.jsx",
                    "NotFound.jsx"
                ],
                "services": [
                    "api.js",
                    "authService.js",
                    "chatService.js",
                    "documentService.js"
                ],
                "context": [],
                "hooks": [],
                "routes": [],
                "utils": [],
                "styles": [],
                "__files__": [
                    "App.jsx",
                    "main.jsx"
                ]
            },
            "__files__": [
                "package.json",
                "vite.config.js",
                "Dockerfile"
            ]
        },
        "docs": [
            "SRS.md",
            "HLD.md",
            "LLD.md",
            "API_Documentation.md",
            "Deployment_Guide.md",
            "User_Guide.md"
        ],
        "diagrams": [
            "use_case.png",
            "conceptual_flow.png",
            "architecture.png",
            "dfd_level_0.png",
            "dfd_level_1.png",
            "dfd_level_2.png",
            "sequence_diagram.png",
            "deployment_architecture.png"
        ],
        "datasets": {
            "hr": [],
            "finance": [],
            "engineering": [],
            "legal": [],
            "it": [],
            "procurement": []
        },
        "docker": {
            "nginx": [],
            "postgres": []
        },
        "scripts": [
            "initialize_db.py",
            "ingest_documents.py",
            "rebuild_index.py",
            "backup.py"
        ],
        ".github": {
            "workflows": [
                "ci.yml"
            ]
        },
        "__files__": [
            "docker-compose.yml",
            "README.md",
            "LICENSE",
            ".gitignore"
        ]
    }
}


def create(base_path, structure):
    for name, value in structure.items():
        path = base_path / name

        if isinstance(value, dict):
            path.mkdir(parents=True, exist_ok=True)

            for k, v in value.items():
                if k == "__files__":
                    for file in v:
                        (path / file).touch(exist_ok=True)
                else:
                    create(path, {k: v})

        elif isinstance(value, list):
            path.mkdir(parents=True, exist_ok=True)

            for file in value:
                (path / file).touch(exist_ok=True)


create(Path("."), project)

print("Enterprise Knowledge Assistant project created successfully!")