from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ClickEvents(BaseModel):
    link_id: int
    clicked_at_dt: Any
    referrer: Optional[str]=None


class ReadClickEvents(BaseModel):
    link_id: int
    clicked_at_dt: Any
    referrer: Optional[str]=None
    class Config:
        from_attributes = True


class Links(BaseModel):
    user_id: int
    title: str
    url: str
    position: int
    is_active: int
    total_clicks: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLinks(BaseModel):
    user_id: int
    title: str
    url: str
    position: int
    is_active: int
    total_clicks: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PageViews(BaseModel):
    profile_id: int
    viewed_at_dt: Any
    referrer: Optional[str]=None


class ReadPageViews(BaseModel):
    profile_id: int
    viewed_at_dt: Any
    referrer: Optional[str]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    username: str
    display_name: str
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    page_theme: str
    button_style: str
    youtube_url: Optional[str]=None
    youtube_visible: int
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    username: str
    display_name: str
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    page_theme: str
    button_style: str
    youtube_url: Optional[str]=None
    youtube_visible: int
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: int = Field(...)
    username: str = Field(..., max_length=50)
    display_name: str = Field(..., max_length=100)
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    page_theme: str = Field(..., max_length=50)
    button_style: str = Field(..., max_length=20)
    youtube_url: Optional[str]=None
    youtube_visible: int = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    username: str = Field(..., max_length=50)
    display_name: str = Field(..., max_length=100)
    bio: Optional[str]=None
    avatar_url: Optional[str]=None
    page_theme: str = Field(..., max_length=50)
    button_style: str = Field(..., max_length=20)
    youtube_url: Optional[str]=None
    youtube_visible: int = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostClickEvents(BaseModel):
    link_id: int = Field(...)
    clicked_at_dt: str = Field(..., max_length=100)
    referrer: Optional[str]=None

    class Config:
        from_attributes = True



class PutClickEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    link_id: Union[int, float] = Field(...)
    clicked_at_dt: str = Field(..., max_length=100)
    referrer: Optional[str]=None

    class Config:
        from_attributes = True



class PostLinks(BaseModel):
    user_id: int = Field(...)
    title: str = Field(..., max_length=100)
    url: str = Field(..., max_length=100)
    position: int = Field(...)
    is_active: int = Field(...)
    total_clicks: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLinksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    title: str = Field(..., max_length=100)
    url: str = Field(..., max_length=100)
    position: int = Field(...)
    is_active: int = Field(...)
    total_clicks: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPageViews(BaseModel):
    profile_id: int = Field(...)
    viewed_at_dt: str = Field(..., max_length=100)
    referrer: Optional[str]=None

    class Config:
        from_attributes = True



class PutPageViewsId(BaseModel):
    id: str = Field(..., max_length=100)
    profile_id: int = Field(...)
    viewed_at_dt: str = Field(..., max_length=100)
    referrer: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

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


class GetClickEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_click_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClickEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_click_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLinksIdQueryParams(BaseModel):
    """Query parameter validation for get_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLinksIdQueryParams(BaseModel):
    """Query parameter validation for delete_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPageViewsIdQueryParams(BaseModel):
    """Query parameter validation for get_page_views_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePageViewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_page_views_id"""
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
