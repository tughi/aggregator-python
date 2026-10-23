import logging

import click
from flask import Blueprint
from sqlalchemy import create_mock_engine

from aggregator import engine
from aggregator.models import db

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

blueprint = Blueprint("cli", __name__, cli_group=None)


@blueprint.cli.command("create-database")
@click.option("--sql", is_flag=True, help="Print the SQL for the database creation")
def create_database(sql: bool):
    if sql:
        logger.debug("Printing the SQL for the database creation")

        def print_statement(statement, *multiparams, **params):
            click.echo(f"{str(statement.compile(dialect=mock_engine.dialect)).strip()};\n")

        mock_engine = create_mock_engine(db.engine.url, print_statement)
        db.metadata.create_all(mock_engine, checkfirst=False)
        return

    logger.debug("Creating database")
    db.create_all()


@blueprint.cli.command("update-feeds")
def update_feeds():
    logger.debug("Updating feeds")
    engine.update_feeds()


@blueprint.cli.command("update-favicons")
def update_favicons():
    logger.debug("Updating favicons")
    engine.update_favicons()
