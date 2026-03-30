from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Boards(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBoards(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Columns(BaseModel):
    board_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    position: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadColumns(BaseModel):
    board_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    position: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Cards(BaseModel):
    column_id: Optional[Union[int, float]]=None
    assignee_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    position: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCards(BaseModel):
    column_id: Optional[Union[int, float]]=None
    assignee_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    position: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBoards(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBoardsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostColumns(BaseModel):
    board_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    position: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutColumnsId(BaseModel):
    id: Union[int, float] = Field(...)
    board_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    position: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCards(BaseModel):
    column_id: Optional[Union[int, float]]=None
    assignee_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    position: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCardsId(BaseModel):
    id: Union[int, float] = Field(...)
    column_id: Optional[Union[int, float]]=None
    assignee_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    position: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBoardsIdQueryParams(BaseModel):
    """Query parameter validation for get_boards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBoardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_boards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetColumnsIdQueryParams(BaseModel):
    """Query parameter validation for get_columns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteColumnsIdQueryParams(BaseModel):
    """Query parameter validation for delete_columns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCardsIdQueryParams(BaseModel):
    """Query parameter validation for get_cards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCardsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cards_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
