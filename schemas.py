from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    hourly_rate: Optional[float]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadParkingLots(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    hourly_rate: Optional[float]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_covered: Optional[int]=None
    is_available: Optional[int]=None
    created_at: Optional[Any]=None


class ReadParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_covered: Optional[int]=None
    is_available: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    license_plate: Optional[str]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    actual_exit_time: Optional[Any]=None
    estimated_cost: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    license_plate: Optional[str]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    actual_exit_time: Optional[Any]=None
    estimated_cost: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    booking_id: Optional[int]=None
    amount: Optional[float]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    transaction_status: Optional[str]=None
    transaction_date: Optional[Any]=None


class ReadPayments(BaseModel):
    booking_id: Optional[int]=None
    amount: Optional[float]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    transaction_status: Optional[str]=None
    transaction_date: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPayments(BaseModel):
    booking_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    transaction_status: Optional[str]=None
    transaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Optional[int]=None
    booking_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    transaction_status: Optional[str]=None
    transaction_date: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    operator_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    hourly_rate: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpots(BaseModel):
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_covered: Optional[int]=None
    is_available: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: Optional[int]=None
    lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_covered: Optional[int]=None
    is_available: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Optional[int]=None
    operator_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    hourly_rate: Optional[Any]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    license_plate: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    actual_exit_time: Optional[str]=None
    estimated_cost: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    spot_id: Optional[int]=None
    license_plate: Optional[str]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    actual_exit_time: Optional[str]=None
    estimated_cost: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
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


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
