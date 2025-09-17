from sqlalchemy.orm import declarative_base
from sqlalchemy import DATE, Column, DateTime, Float, Integer, String
from config import Settings

Base = declarative_base()
settings = Settings()

class Concept(Base):
    """
    This class represents an ORM mapping to the OMOP concept table
    """

    __tablename__ = "concept"
    __table_args__ = {"schema": settings.db_schema}

    concept_id = Column(Integer, primary_key=True)
    concept_name = Column(String)
    domain_id = Column(String)
    vocabulary_id = Column(String)
    concept_class_id = Column(String)
    standard_concept = Column(String)
    concept_code = Column(String)
    valid_start_date = Column(DATE)
    valid_end_date = Column(DATE)
    invalid_reason = Column(String)

    def __repr__(self) -> str:
        return super().__repr__()

class Person(Base):
    __tablename__ = "person"
    __table_args__ = {"schema": settings.db_schema}

    person_id = Column(Integer, primary_key=True)
    gender_concept_id = Column(Integer)
    year_of_birth = Column(Integer)
    month_of_birth = Column(Integer)
    day_of_birth = Column(Integer)
    birth_datetime = Column(DateTime)
    race_concept_id = Column(Integer)
    ethnicity_concept_id = Column(Integer)
    location_id = Column(Integer)
    provider_id = Column(Integer)
    care_site_id = Column(Integer)
    person_source_value = Column(String)
    gender_source_value = Column(String)
    gender_source_concept_id = Column(Integer)
    race_source_value = Column(String)
    race_source_concept_id = Column(Integer)
    ethnicity_source_value = Column(String)
    ethnicity_source_concept_id = Column(Integer)

class Measurement(Base):
    __tablename__ = "measurement"
    __table_args__ = {"schema": settings.db_schema}

    measurement_id = Column(Integer, primary_key=True)
    person_id = Column(Integer)
    measurement_concept_id = Column(Integer)
    measurement_date = Column(DATE)
    measurement_datetime = Column(DateTime)
    measurement_type_concept_id = Column(Integer)
    operator_concept_id = Column(Integer)
    value_as_number = Column(Float)
    value_as_concept_id = Column(Integer)
    unit_concept_id = Column(Integer)
    range_low = Column(Float)
    range_high = Column(Float)
    provider_id = Column(Integer)
    visit_occurrence_id = Column(Integer)
    visit_detail_id = Column(Integer)
    measurement_source_value = Column(String)
    measurement_source_concept_id = Column(Integer)
    unit_source_value = Column(String)
    unit_source_concept_id = Column(Integer)
    value_source_value = Column(String)
    measurement_event_id = Column(Integer)
    meas_event_field_concept_id = Column(Integer)
