#!/bin/bash
conda activate transcription
uvicorn main:app --reload
