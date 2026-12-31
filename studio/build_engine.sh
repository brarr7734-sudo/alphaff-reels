#!/bin/bash
# Run this after a change in src/. It makes engine.b.js again (three 0.188 + esbuild, in /tmp).
S="$(cd "$(dirname "$0")" && pwd)"; mkdir -p /tmp/eb && cd /tmp/eb && { [ -d node_modules/three ] || { npm init -y >/dev/null; npm i --silent three@0.188.0 esbuild; }; }
rm -rf src; cp -r "$S/src" src; npx esbuild src/engine.js --bundle --minify --format=iife --outfile="$S/engine.b.js" --log-level=warning && ls -l "$S/engine.b.js"
