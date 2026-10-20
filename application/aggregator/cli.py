import logging

from flask import Blueprint

from aggregator import engine
from aggregator.models import db

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

blueprint = Blueprint("cli", __name__, cli_group=None)


@blueprint.cli.command("create-database")
def create_database():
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
