from fastapi import FastAPI,Form,Request,Cookie
import jwt
import pydantic
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import psycopg2
import datetime
from dotenv import load_dotenv
import os