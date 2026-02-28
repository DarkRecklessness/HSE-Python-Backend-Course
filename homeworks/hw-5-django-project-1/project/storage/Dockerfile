FROM postgres:15-alpine

ENV POSTGRES_DB=comments_db
ENV POSTGRES_USER=db_user
ENV POSTGRES_PASSWORD=db_password

COPY init.sql /docker-entrypoint-initdb.d/
