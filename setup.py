#!/usr/bin/env python3
"""
Setup Script - Supply Chain Automation System
Cross-platform setup script (Windows, Mac, Linux)

Author: Pedro Balsamao Dias
"""

import os
import sys
import subprocess
from pathlib import Path


def check_git():
    """Check if Git is installed."""
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        print("✅ Git encontrado!")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Git não encontrado!")
        print("Por favor, instale o Git:")
        print("Windows: https://git-scm.com/download/win")
        print("Mac: brew install git")
        print("Linux: sudo apt-get install git")
        return False


def setup_project():
    """Setup the project for GitHub."""
    print("\n" + "="*60)
    print("🚀 SUPPLY CHAIN AUTOMATION - SETUP")
    print("="*60)
    
    # Check Git
    if not check_git():
        return False
    
    # Get current directory
    current_dir = Path.cwd()
    print(f"\n📁 Diretório atual: {current_dir}")
    
    # Check if we're in the right directory
    if not (current_dir / "inventory_automation.py").exists():
        print("❌ Erro: Não encontrei o arquivo inventory_automation.py")
        print("Certifique-se de rodar este script na pasta do projeto!")
        return False
    
    print("✅ Arquivos do projeto encontrados!")
    
    # Initialize git if not already
    git_dir = current_dir / ".git"
    if not git_dir.exists():
        print("\n🔧 Inicializando repositório Git...")
        subprocess.run(["git", "init"], check=True)
        print("✅ Repositório Git inicializado!")
    else:
        print("✅ Repositório Git já existe")
    
    # Add files
    print("\n📤 Adicionando arquivos ao Git...")
    subprocess.run(["git", "add", "."], check=True)
    
    # Commit
    print("💾 Criando commit inicial...")
    try:
        subprocess.run(
            ["git", "commit", "-m", "Initial commit: Supply chain automation system"],
            check=True
        )
        print("✅ Commit criado!")
    except subprocess.CalledProcessError:
        print("⚠️  Nada para commitar (ou commit já existe)")
    
    print("\n" + "="*60)
    print("🎉 SETUP COMPLETADO!")
    print("="*60)
    print("\nPróximos passos:")
    print("\n1. Crie uma conta em https://github.com (se não tiver)")
    print("\n2. Crie um novo repositório:")
    print("   - Clique no '+' → New repository")
    print("   - Nome: supply-chain-automation")
    print("   - Deixe PÚBLICO")
    print("   - NÃO marque 'Initialize with README'")
    print("   - Clique em 'Create repository'")
    print("\n3. Execute estes comandos:")
    print("   git remote add origin https://github.com/SEU-USUARIO/supply-chain-automation.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    print("\n" + "="*60)
    
    return True


if __name__ == "__main__":
    try:
        success = setup_project()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrompido pelo usuário")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Erro durante setup: {e}")
        sys.exit(1)
