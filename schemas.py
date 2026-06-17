from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ApiKeys(BaseModel):
    user_id: int
    provider: str
    key_value: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadApiKeys(BaseModel):
    user_id: int
    provider: str
    key_value: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Conversations(BaseModel):
    user_id: int
    title: str
    model_slug: str
    system_prompt: Optional[str]=None
    tags: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadConversations(BaseModel):
    user_id: int
    title: str
    model_slug: str
    system_prompt: Optional[str]=None
    tags: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    conversation_id: int
    role: str
    content: str
    model_slug: Optional[str]=None
    token_count: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    conversation_id: int
    role: str
    content: str
    model_slug: Optional[str]=None
    token_count: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SystemPromptTemplates(BaseModel):
    user_id: int
    name: str
    description: Optional[str]=None
    prompt_content: str
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadSystemPromptTemplates(BaseModel):
    user_id: int
    name: str
    description: Optional[str]=None
    prompt_content: str
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    preferences: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    preferences: Optional[str]=None
    created_at_dt: Optional[Any]=None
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




class PostApiKeys(BaseModel):
    user_id: int = Field(...)
    provider: str = Field(..., max_length=50)
    key_value: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutApiKeysId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    provider: str = Field(..., max_length=50)
    key_value: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: int = Field(...)
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    preferences: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    preferences: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    conversation_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=20)
    content: str = Field(..., max_length=100)
    model_slug: Optional[str]=None
    token_count: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConversations(BaseModel):
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    model_slug: str = Field(..., max_length=50)
    system_prompt: Optional[str]=None
    tags: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConversationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    model_slug: str = Field(..., max_length=50)
    system_prompt: Optional[str]=None
    tags: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    conversation_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=20)
    content: str = Field(..., max_length=100)
    model_slug: Optional[str]=None
    token_count: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSystemPromptTemplates(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    prompt_content: str = Field(..., max_length=100)
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSystemPromptTemplatesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    prompt_content: str = Field(..., max_length=100)
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSystemPromptTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for get_system_prompt_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetApiKeysIdQueryParams(BaseModel):
    """Query parameter validation for get_api_keys_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteApiKeysIdQueryParams(BaseModel):
    """Query parameter validation for delete_api_keys_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConversationsIdQueryParams(BaseModel):
    """Query parameter validation for get_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSystemPromptTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_system_prompt_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConversationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
