@echo off
cd /d "%~dp0"
npm --prefix frontend run dev -- --host 0.0.0.0
