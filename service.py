from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    full_name: str = raw_data.full_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_boards(request: Request, db: Session):

    query = db.query(models.Boards)

    boards_all = query.all()
    boards_all = (
        [new_data.to_dict() for new_data in boards_all] if boards_all else boards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boards_all": boards_all},
    }
    return res


async def get_boards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Boards)
    query = query.filter(and_(models.Boards.id == id))

    boards_one = query.first()

    boards_one = (
        (boards_one.to_dict() if hasattr(boards_one, "to_dict") else vars(boards_one))
        if boards_one
        else boards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boards_one": boards_one},
    }
    return res


async def post_boards(
    request: Request,
    db: Session,
    raw_data: schemas.PostBoards,
):
    owner_id: Union[int, float] = raw_data.owner_id
    title: str = raw_data.title
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "owner_id": owner_id,
        "created_at_dt": created_at_dt,
    }
    new_boards = models.Boards(**record_to_be_added)
    db.add(new_boards)
    db.commit()
    # db.refresh(new_boards)
    boards_inserted_record = new_boards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boards_inserted_record": boards_inserted_record},
    }
    return res


async def put_boards_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBoardsId,
):
    id: Union[int, float] = raw_data.id
    owner_id: Union[int, float] = raw_data.owner_id
    title: str = raw_data.title
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Boards)
    query = query.filter(and_(models.Boards.id == id))
    boards_edited_record = query.first()

    if boards_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "owner_id": owner_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(boards_edited_record, key, value)

        db.commit()

        # db.refresh(boards_edited_record)

        boards_edited_record = (
            boards_edited_record.to_dict()
            if hasattr(boards_edited_record, "to_dict")
            else vars(boards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boards_edited_record": boards_edited_record},
    }
    return res


async def delete_boards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Boards)
    query = query.filter(and_(models.Boards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        boards_deleted = record_to_delete.to_dict()
    else:
        boards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"boards_deleted": boards_deleted},
    }
    return res


async def get_columns(request: Request, db: Session):

    query = db.query(models.Columns)

    columns_all = query.all()
    columns_all = (
        [new_data.to_dict() for new_data in columns_all] if columns_all else columns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"columns_all": columns_all},
    }
    return res


async def get_columns_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Columns)
    query = query.filter(and_(models.Columns.id == id))

    columns_one = query.first()

    columns_one = (
        (
            columns_one.to_dict()
            if hasattr(columns_one, "to_dict")
            else vars(columns_one)
        )
        if columns_one
        else columns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"columns_one": columns_one},
    }
    return res


async def post_columns(
    request: Request,
    db: Session,
    raw_data: schemas.PostColumns,
):
    board_id: Union[int, float] = raw_data.board_id
    title: str = raw_data.title
    position: Union[int, float] = raw_data.position
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "board_id": board_id,
        "position": position,
        "created_at_dt": created_at_dt,
    }
    new_columns = models.Columns(**record_to_be_added)
    db.add(new_columns)
    db.commit()
    # db.refresh(new_columns)
    columns_inserted_record = new_columns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"columns_inserted_record": columns_inserted_record},
    }
    return res


async def put_columns_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutColumnsId,
):
    id: Union[int, float] = raw_data.id
    board_id: Union[int, float] = raw_data.board_id
    title: str = raw_data.title
    position: Union[int, float] = raw_data.position
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Columns)
    query = query.filter(and_(models.Columns.id == id))
    columns_edited_record = query.first()

    if columns_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "board_id": board_id,
            "position": position,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(columns_edited_record, key, value)

        db.commit()

        # db.refresh(columns_edited_record)

        columns_edited_record = (
            columns_edited_record.to_dict()
            if hasattr(columns_edited_record, "to_dict")
            else vars(columns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"columns_edited_record": columns_edited_record},
    }
    return res


async def delete_columns_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Columns)
    query = query.filter(and_(models.Columns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        columns_deleted = record_to_delete.to_dict()
    else:
        columns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"columns_deleted": columns_deleted},
    }
    return res


async def get_cards(request: Request, db: Session):

    query = db.query(models.Cards)

    cards_all = query.all()
    cards_all = (
        [new_data.to_dict() for new_data in cards_all] if cards_all else cards_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cards_all": cards_all},
    }
    return res


async def get_cards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Cards)
    query = query.filter(and_(models.Cards.id == id))

    cards_one = query.first()

    cards_one = (
        (cards_one.to_dict() if hasattr(cards_one, "to_dict") else vars(cards_one))
        if cards_one
        else cards_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cards_one": cards_one},
    }
    return res


async def post_cards(
    request: Request,
    db: Session,
    raw_data: schemas.PostCards,
):
    column_id: Union[int, float] = raw_data.column_id
    assignee_id: Union[int, float] = raw_data.assignee_id
    title: str = raw_data.title
    position: Union[int, float] = raw_data.position
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "position": position,
        "column_id": column_id,
        "assignee_id": assignee_id,
        "created_at_dt": created_at_dt,
    }
    new_cards = models.Cards(**record_to_be_added)
    db.add(new_cards)
    db.commit()
    # db.refresh(new_cards)
    cards_inserted_record = new_cards.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cards_inserted_record": cards_inserted_record},
    }
    return res


async def put_cards_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCardsId,
):
    id: Union[int, float] = raw_data.id
    column_id: Union[int, float] = raw_data.column_id
    assignee_id: Union[int, float] = raw_data.assignee_id
    title: str = raw_data.title
    position: Union[int, float] = raw_data.position
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Cards)
    query = query.filter(and_(models.Cards.id == id))
    cards_edited_record = query.first()

    if cards_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "position": position,
            "column_id": column_id,
            "assignee_id": assignee_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(cards_edited_record, key, value)

        db.commit()

        # db.refresh(cards_edited_record)

        cards_edited_record = (
            cards_edited_record.to_dict()
            if hasattr(cards_edited_record, "to_dict")
            else vars(cards_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cards_edited_record": cards_edited_record},
    }
    return res


async def delete_cards_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Cards)
    query = query.filter(and_(models.Cards.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cards_deleted = record_to_delete.to_dict()
    else:
        cards_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cards_deleted": cards_deleted},
    }
    return res
