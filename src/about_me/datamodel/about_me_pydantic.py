from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.11.0"
version = "None"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'about_me',
     'default_range': 'string',
     'description': 'A small LinkML schema describing a professional career '
                    'profile (CV): summary,\n'
                    'employment history, education, projects/leadership, '
                    'publications, talks, and skills.\n'
                    'The CV website is generated from data validated against this '
                    'schema.',
     'id': 'https://w3id.org/sierra-moxon/about-me',
     'imports': ['linkml:types'],
     'license': 'Apache-2.0',
     'name': 'about-me',
     'prefixes': {'about_me': {'prefix_prefix': 'about_me',
                               'prefix_reference': 'https://w3id.org/sierra-moxon/about-me/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'schema': {'prefix_prefix': 'schema',
                             'prefix_reference': 'http://schema.org/'}},
     'see_also': ['https://sierra-moxon.github.io/about-me'],
     'source_file': 'src/about_me/schema/about_me.yaml',
     'title': 'About Me — Career Profile Data Model'} )

class AuthorRole(str, Enum):
    """
    The nature of an author's contribution to a publication.
    """
    FIRST_AUTHOR = "FIRST_AUTHOR"
    """
    First (lead) author.
    """
    CO_LEAD = "CO_LEAD"
    """
    Co-lead / co-first author.
    """
    CO_AUTHOR = "CO_AUTHOR"
    """
    Contributing co-author.
    """
    CONSORTIUM = "CONSORTIUM"
    """
    Author as part of a named consortium.
    """


class TeachingFormat(str, Enum):
    """
    The kind of teaching activity.
    """
    TUTORIAL = "TUTORIAL"
    """
    A hands-on tutorial.
    """
    WORKSHOP = "WORKSHOP"
    """
    A workshop or training session.
    """
    COURSE = "COURSE"
    """
    A multi-session course.
    """
    LECTURE = "LECTURE"
    """
    An invited or guest lecture.
    """



class NamedThing(ConfiguredBaseModel):
    """
    A generic grouping for any identifiable entity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'class_uri': 'schema:Thing',
         'from_schema': 'https://w3id.org/sierra-moxon/about-me'})

    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class CV(ConfiguredBaseModel):
    """
    The top-level container for a career profile. Holds the profile block and the ordered collections that make up the CV.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me', 'tree_root': True})

    profile: Profile = Field(default=..., description="""The header block with name, title, tagline, summary, and links.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    positions: Optional[list[Position]] = Field(default=None, description="""Employment history, most recent first.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    leadership: Optional[list[Leadership]] = Field(default=None, description="""Leadership, supervisory, and community-governance roles.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    grants: Optional[list[Grant]] = Field(default=None, description="""Grants and funded programs (grantsmanship / PI roles).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    education: Optional[list[Education]] = Field(default=None, description="""Degrees and formal training.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    projects: Optional[list[Project]] = Field(default=None, description="""Key projects and the role held in each.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    skill_groups: Optional[list[SkillGroup]] = Field(default=None, description="""Skills organized by category.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""Selected publications (curated highlights).""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    teaching: Optional[list[Teaching]] = Field(default=None, description="""Teaching, tutorials, workshops, and courses.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })
    talks: Optional[list[Talk]] = Field(default=None, description="""Selected invited talks and presentations.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CV']} })


class Profile(ConfiguredBaseModel):
    """
    The identity and summary shown at the top of the CV, plus professional links.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'name': {'name': 'name', 'required': True},
                        'title': {'name': 'title', 'required': True}}})

    name: str = Field(default=..., description="""A human-readable name for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    title: str = Field(default=..., description="""A professional title, e.g. \"Research Software Engineer\".""", json_schema_extra = { "linkml_meta": {'domain_of': ['Profile']} })
    tagline: Optional[str] = Field(default=None, description="""A short one-line descriptor shown under the name.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Profile']} })
    summary: Optional[str] = Field(default=None, description="""A brief professional summary paragraph.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Profile']} })
    github: Optional[str] = Field(default=None, description="""URL of a GitHub profile.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Profile']} })
    orcid: Optional[str] = Field(default=None, description="""URL of an ORCID record.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Profile']} })
    linkedin: Optional[str] = Field(default=None, description="""URL of a LinkedIn profile.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Profile']} })
    mybibliography: Optional[str] = Field(default=None, description="""URL of a public bibliography (e.g. NCBI My Bibliography).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Profile']} })


class Position(NamedThing):
    """
    A single role held at an organization.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'organization': {'name': 'organization', 'required': True},
                        'role': {'name': 'role', 'required': True},
                        'start_year': {'name': 'start_year', 'required': True}}})

    role: str = Field(default=..., description="""The role or job title held.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant', 'Project']} })
    organization: str = Field(default=..., description="""The employing or hosting organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership']} })
    location: Optional[str] = Field(default=None, description="""City/State (or \"Remote\") for a position.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position']} })
    start_year: int = Field(default=..., description="""The year a role or activity began.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant']} })
    end_year: Optional[int] = Field(default=None, description="""The year a role ended; omit for an ongoing (\"present\") role.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant']} })
    highlights: Optional[list[str]] = Field(default=None, description="""Notable accomplishments or responsibilities.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Leadership(NamedThing):
    """
    A leadership, supervisory, or community-governance role. Uses the inherited name slot for the body or team led, and description for the scope of the role.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'role': {'name': 'role', 'required': True}}})

    role: str = Field(default=..., description="""The role or job title held.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant', 'Project']} })
    organization: Optional[str] = Field(default=None, description="""The employing or hosting organization.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership']} })
    start_year: Optional[int] = Field(default=None, description="""The year a role or activity began.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant']} })
    end_year: Optional[int] = Field(default=None, description="""The year a role ended; omit for an ongoing (\"present\") role.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Grant(NamedThing):
    """
    A grant or funded program and the role held on it. Uses the inherited name slot for the grant/program title.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'name': {'name': 'name', 'required': True},
                        'role': {'name': 'role', 'required': True}}})

    role: str = Field(default=..., description="""The role or job title held.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant', 'Project']} })
    funder: Optional[str] = Field(default=None, description="""The funding agency or program (e.g. \"NIH\", \"DOE/BER\").""", json_schema_extra = { "linkml_meta": {'domain_of': ['Grant']} })
    award_id: Optional[str] = Field(default=None, description="""The award or grant number, if public.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Grant']} })
    start_year: Optional[int] = Field(default=None, description="""The year a role or activity began.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant']} })
    end_year: Optional[int] = Field(default=None, description="""The year a role ended; omit for an ongoing (\"present\") role.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant']} })
    url: Optional[str] = Field(default=None, description="""A relevant URL for a thing (e.g. a project homepage).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Grant', 'Project', 'Publication', 'Talk', 'Teaching']} })
    name: str = Field(default=..., description="""A human-readable name for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Education(NamedThing):
    """
    A degree or period of formal training at an institution.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'institution': {'name': 'institution', 'required': True}}})

    institution: str = Field(default=..., description="""The school or institution attended.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Education']} })
    degree: Optional[str] = Field(default=None, description="""The degree earned, e.g. \"BA\"; omit for non-degree study.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Education']} })
    field: Optional[str] = Field(default=None, description="""The field of study.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Education']} })
    year: Optional[int] = Field(default=None, description="""The year associated with an entry.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Education', 'Publication', 'Talk', 'Teaching']} })
    name: Optional[str] = Field(default=None, description="""A human-readable name for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Project(NamedThing):
    """
    A project or program and the role held in it. Uses the inherited name and description slots for the project name and summary.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'name': {'name': 'name', 'required': True}}})

    role: Optional[str] = Field(default=None, description="""The role or job title held.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Position', 'Leadership', 'Grant', 'Project']} })
    url: Optional[str] = Field(default=None, description="""A relevant URL for a thing (e.g. a project homepage).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Grant', 'Project', 'Publication', 'Talk', 'Teaching']} })
    repo: Optional[str] = Field(default=None, description="""URL of a source-code repository (e.g. GitHub) that evidences the work and leadership on a project.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Project']} })
    paper: Optional[str] = Field(default=None, description="""URL (typically a DOI) of a publication that describes or validates the work on a project.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Project']} })
    tags: Optional[list[str]] = Field(default=None, description="""Short keyword tags.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Project']} })
    name: str = Field(default=..., description="""A human-readable name for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Publication(NamedThing):
    """
    A publication. Uses the inherited name slot for the title.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'name': {'description': 'The title of the publication.',
                                 'name': 'name',
                                 'required': True}}})

    authors: Optional[str] = Field(default=None, description="""The author list, as a display string.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    venue: Optional[str] = Field(default=None, description="""The journal, conference, or venue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication', 'Talk', 'Teaching']} })
    year: Optional[int] = Field(default=None, description="""The year associated with an entry.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Education', 'Publication', 'Talk', 'Teaching']} })
    doi: Optional[str] = Field(default=None, description="""The DOI (bare identifier or URL).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    author_role: Optional[AuthorRole] = Field(default=None, description="""The contributing author role on a publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication']} })
    url: Optional[str] = Field(default=None, description="""A relevant URL for a thing (e.g. a project homepage).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Grant', 'Project', 'Publication', 'Talk', 'Teaching']} })
    name: str = Field(default=..., description="""The title of the publication.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Talk(NamedThing):
    """
    An invited talk, tutorial, or workshop. Uses the inherited name slot for the title.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'name': {'description': 'The title of the talk.',
                                 'name': 'name',
                                 'required': True}}})

    venue: Optional[str] = Field(default=None, description="""The journal, conference, or venue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication', 'Talk', 'Teaching']} })
    year: Optional[int] = Field(default=None, description="""The year associated with an entry.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Education', 'Publication', 'Talk', 'Teaching']} })
    url: Optional[str] = Field(default=None, description="""A relevant URL for a thing (e.g. a project homepage).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Grant', 'Project', 'Publication', 'Talk', 'Teaching']} })
    name: str = Field(default=..., description="""The title of the talk.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class Teaching(NamedThing):
    """
    A teaching activity — a tutorial, workshop, course, or lecture. Uses the inherited name slot for the title.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'name': {'description': 'The title of the teaching activity.',
                                 'name': 'name',
                                 'required': True}}})

    format: Optional[TeachingFormat] = Field(default=None, description="""The kind of teaching activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Teaching']} })
    venue: Optional[str] = Field(default=None, description="""The journal, conference, or venue.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Publication', 'Talk', 'Teaching']} })
    year: Optional[int] = Field(default=None, description="""The year associated with an entry.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Education', 'Publication', 'Talk', 'Teaching']} })
    url: Optional[str] = Field(default=None, description="""A relevant URL for a thing (e.g. a project homepage).""", json_schema_extra = { "linkml_meta": {'domain_of': ['Grant', 'Project', 'Publication', 'Talk', 'Teaching']} })
    name: str = Field(default=..., description="""The title of the teaching activity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing', 'Profile'], 'slot_uri': 'schema:name'} })
    description: Optional[str] = Field(default=None, description="""A human-readable description for a thing.""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedThing'], 'slot_uri': 'schema:description'} })


class SkillGroup(ConfiguredBaseModel):
    """
    A named category of skills.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://w3id.org/sierra-moxon/about-me',
         'slot_usage': {'category': {'name': 'category', 'required': True},
                        'skills': {'name': 'skills', 'required': True}}})

    category: str = Field(default=..., description="""The name of a skill category.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SkillGroup']} })
    skills: list[str] = Field(default=..., description="""Individual skills within a category.""", json_schema_extra = { "linkml_meta": {'domain_of': ['SkillGroup']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
NamedThing.model_rebuild()
CV.model_rebuild()
Profile.model_rebuild()
Position.model_rebuild()
Leadership.model_rebuild()
Grant.model_rebuild()
Education.model_rebuild()
Project.model_rebuild()
Publication.model_rebuild()
Talk.model_rebuild()
Teaching.model_rebuild()
SkillGroup.model_rebuild()
