#!/bin/bash
cd /Users/yashsingh/crypto-etl-project
source venv/bin/activate
python3 load.py >> pipeline.log 2>&1
