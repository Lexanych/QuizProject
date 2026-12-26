FROM python:3.12-slim-bookworm
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY Quiz/templatetags /app/
RUN python manage.py collectstatic --noinput

EXPOSE 8000
CMD sh -c "python manage.py migrate && gunicorn QuizProject.wsgi -b 0.0.0.0:8000"