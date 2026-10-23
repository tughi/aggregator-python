"""Tests the `flask` CLI commands."""

from sqlalchemy import inspect

from aggregator.models import db


def test_create_database_command_creates_the_missing_tables(app):
    db.drop_all()

    result = app.test_cli_runner().invoke(args=["create-database"])

    assert result.exit_code == 0, result.output
    assert set(inspect(db.engine).get_table_names()) == {"feeds", "entries"}


def test_create_database_command_prints_the_sql_instead_of_running_it(app):
    db.drop_all()

    result = app.test_cli_runner().invoke(args=["create-database", "--sql"])

    assert result.exit_code == 0, result.output
    assert "CREATE TABLE entries (" in result.output
    assert "CREATE INDEX entries_unread ON entries (publish_time, id) WHERE read_time IS NULL;" in result.output
    assert inspect(db.engine).get_table_names() == []
