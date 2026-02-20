#!/bin/bash
set -euo pipefail

# AI Growth Agency — Session Start Hook
# Installs Python dependencies and prepares the environment for Claude Code web

echo "🚀 AI Growth Agency — Setting up Claude Code environment..."
echo ""

# Install Python dependencies
echo "📦 Installing Python dependencies..."
pip install -q -r requirements.txt
echo "✅ Dependencies installed (anthropic package ready)"
echo ""

# Show quick start instructions
echo "📋 Quick Start:"
echo "  1. Export your API key:"
echo "     export ANTHROPIC_API_KEY='your-key-here'"
echo ""
echo "  2. Launch the agency:"
echo "     python run.py"
echo ""
echo "  3. Use /hire to create your first marketing employee"
echo ""
echo "✨ Setup complete! Ready to run: python run.py"
