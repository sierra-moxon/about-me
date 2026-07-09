# Auto generated from about_me.yaml by pythongen.py version: 0.0.1
# Generation date: 2026-07-09T16:06:59
# Schema: about-me
#
# id: https://w3id.org/sierra-moxon/about-me
# description: A small LinkML schema describing a professional career profile (CV): summary,
#   employment history, education, projects/leadership, publications, talks, and skills.
#   The CV website is generated from data validated against this schema.
# license: Apache-2.0

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Integer, String, Uri
from linkml_runtime.utils.metamodelcore import URI

metamodel_version = "1.11.0"
version = None

# Namespaces
ABOUT_ME = CurieNamespace('about_me', 'https://w3id.org/sierra-moxon/about-me/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
DEFAULT_ = ABOUT_ME


# Types

# Class references



@dataclass(repr=False)
class NamedThing(YAMLRoot):
    """
    A generic grouping for any identifiable entity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SCHEMA["Thing"]
    class_class_curie: ClassVar[str] = "schema:Thing"
    class_name: ClassVar[str] = "NamedThing"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.NamedThing

    name: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CV(YAMLRoot):
    """
    The top-level container for a career profile. Holds the profile block and the ordered collections that make up the
    CV.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["CV"]
    class_class_curie: ClassVar[str] = "about_me:CV"
    class_name: ClassVar[str] = "CV"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.CV

    profile: Union[dict, "Profile"] = None
    positions: Optional[Union[Union[dict, "Position"], list[Union[dict, "Position"]]]] = empty_list()
    leadership: Optional[Union[Union[dict, "Leadership"], list[Union[dict, "Leadership"]]]] = empty_list()
    grants: Optional[Union[Union[dict, "Grant"], list[Union[dict, "Grant"]]]] = empty_list()
    education: Optional[Union[Union[dict, "Education"], list[Union[dict, "Education"]]]] = empty_list()
    projects: Optional[Union[Union[dict, "Project"], list[Union[dict, "Project"]]]] = empty_list()
    skill_groups: Optional[Union[Union[dict, "SkillGroup"], list[Union[dict, "SkillGroup"]]]] = empty_list()
    publications: Optional[Union[Union[dict, "Publication"], list[Union[dict, "Publication"]]]] = empty_list()
    teaching: Optional[Union[Union[dict, "Teaching"], list[Union[dict, "Teaching"]]]] = empty_list()
    talks: Optional[Union[Union[dict, "Talk"], list[Union[dict, "Talk"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.profile):
            self.MissingRequiredField("profile")
        if not isinstance(self.profile, Profile):
            self.profile = Profile(**as_dict(self.profile))

        self._normalize_inlined_as_list(slot_name="positions", slot_type=Position, key_name="role", keyed=False)

        self._normalize_inlined_as_list(slot_name="leadership", slot_type=Leadership, key_name="role", keyed=False)

        self._normalize_inlined_as_list(slot_name="grants", slot_type=Grant, key_name="role", keyed=False)

        self._normalize_inlined_as_list(slot_name="education", slot_type=Education, key_name="institution", keyed=False)

        self._normalize_inlined_as_list(slot_name="projects", slot_type=Project, key_name="name", keyed=False)

        self._normalize_inlined_as_list(slot_name="skill_groups", slot_type=SkillGroup, key_name="category", keyed=False)

        self._normalize_inlined_as_list(slot_name="publications", slot_type=Publication, key_name="name", keyed=False)

        self._normalize_inlined_as_list(slot_name="teaching", slot_type=Teaching, key_name="name", keyed=False)

        self._normalize_inlined_as_list(slot_name="talks", slot_type=Talk, key_name="name", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Profile(YAMLRoot):
    """
    The identity and summary shown at the top of the CV, plus professional links.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Profile"]
    class_class_curie: ClassVar[str] = "about_me:Profile"
    class_name: ClassVar[str] = "Profile"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Profile

    name: str = None
    title: str = None
    tagline: Optional[str] = None
    summary: Optional[str] = None
    github: Optional[Union[str, URI]] = None
    orcid: Optional[Union[str, URI]] = None
    linkedin: Optional[Union[str, URI]] = None
    mybibliography: Optional[Union[str, URI]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, str):
            self.title = str(self.title)

        if self.tagline is not None and not isinstance(self.tagline, str):
            self.tagline = str(self.tagline)

        if self.summary is not None and not isinstance(self.summary, str):
            self.summary = str(self.summary)

        if self.github is not None and not isinstance(self.github, URI):
            self.github = URI(self.github)

        if self.orcid is not None and not isinstance(self.orcid, URI):
            self.orcid = URI(self.orcid)

        if self.linkedin is not None and not isinstance(self.linkedin, URI):
            self.linkedin = URI(self.linkedin)

        if self.mybibliography is not None and not isinstance(self.mybibliography, URI):
            self.mybibliography = URI(self.mybibliography)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Position(NamedThing):
    """
    A single role held at an organization.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Position"]
    class_class_curie: ClassVar[str] = "about_me:Position"
    class_name: ClassVar[str] = "Position"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Position

    role: str = None
    organization: str = None
    start_year: int = None
    location: Optional[str] = None
    end_year: Optional[int] = None
    highlights: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.role):
            self.MissingRequiredField("role")
        if not isinstance(self.role, str):
            self.role = str(self.role)

        if self._is_empty(self.organization):
            self.MissingRequiredField("organization")
        if not isinstance(self.organization, str):
            self.organization = str(self.organization)

        if self._is_empty(self.start_year):
            self.MissingRequiredField("start_year")
        if not isinstance(self.start_year, int):
            self.start_year = int(self.start_year)

        if self.location is not None and not isinstance(self.location, str):
            self.location = str(self.location)

        if self.end_year is not None and not isinstance(self.end_year, int):
            self.end_year = int(self.end_year)

        if not isinstance(self.highlights, list):
            self.highlights = [self.highlights] if self.highlights is not None else []
        self.highlights = [v if isinstance(v, str) else str(v) for v in self.highlights]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Leadership(NamedThing):
    """
    A leadership, supervisory, or community-governance role. Uses the inherited name slot for the body or team led,
    and description for the scope of the role.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Leadership"]
    class_class_curie: ClassVar[str] = "about_me:Leadership"
    class_name: ClassVar[str] = "Leadership"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Leadership

    role: str = None
    organization: Optional[str] = None
    start_year: Optional[int] = None
    end_year: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.role):
            self.MissingRequiredField("role")
        if not isinstance(self.role, str):
            self.role = str(self.role)

        if self.organization is not None and not isinstance(self.organization, str):
            self.organization = str(self.organization)

        if self.start_year is not None and not isinstance(self.start_year, int):
            self.start_year = int(self.start_year)

        if self.end_year is not None and not isinstance(self.end_year, int):
            self.end_year = int(self.end_year)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Grant(NamedThing):
    """
    A grant or funded program and the role held on it. Uses the inherited name slot for the grant/program title.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Grant"]
    class_class_curie: ClassVar[str] = "about_me:Grant"
    class_name: ClassVar[str] = "Grant"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Grant

    role: str = None
    name: str = None
    funder: Optional[str] = None
    award_id: Optional[str] = None
    start_year: Optional[int] = None
    end_year: Optional[int] = None
    url: Optional[Union[str, URI]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.role):
            self.MissingRequiredField("role")
        if not isinstance(self.role, str):
            self.role = str(self.role)

        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self.funder is not None and not isinstance(self.funder, str):
            self.funder = str(self.funder)

        if self.award_id is not None and not isinstance(self.award_id, str):
            self.award_id = str(self.award_id)

        if self.start_year is not None and not isinstance(self.start_year, int):
            self.start_year = int(self.start_year)

        if self.end_year is not None and not isinstance(self.end_year, int):
            self.end_year = int(self.end_year)

        if self.url is not None and not isinstance(self.url, URI):
            self.url = URI(self.url)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Education(NamedThing):
    """
    A degree or period of formal training at an institution.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Education"]
    class_class_curie: ClassVar[str] = "about_me:Education"
    class_name: ClassVar[str] = "Education"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Education

    institution: str = None
    degree: Optional[str] = None
    field: Optional[str] = None
    year: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.institution):
            self.MissingRequiredField("institution")
        if not isinstance(self.institution, str):
            self.institution = str(self.institution)

        if self.degree is not None and not isinstance(self.degree, str):
            self.degree = str(self.degree)

        if self.field is not None and not isinstance(self.field, str):
            self.field = str(self.field)

        if self.year is not None and not isinstance(self.year, int):
            self.year = int(self.year)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Project(NamedThing):
    """
    A project or program and the role held in it. Uses the inherited name and description slots for the project name
    and summary.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Project"]
    class_class_curie: ClassVar[str] = "about_me:Project"
    class_name: ClassVar[str] = "Project"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Project

    name: str = None
    role: Optional[str] = None
    url: Optional[Union[str, URI]] = None
    repo: Optional[Union[str, URI]] = None
    paper: Optional[Union[str, URI]] = None
    tags: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self.role is not None and not isinstance(self.role, str):
            self.role = str(self.role)

        if self.url is not None and not isinstance(self.url, URI):
            self.url = URI(self.url)

        if self.repo is not None and not isinstance(self.repo, URI):
            self.repo = URI(self.repo)

        if self.paper is not None and not isinstance(self.paper, URI):
            self.paper = URI(self.paper)

        if not isinstance(self.tags, list):
            self.tags = [self.tags] if self.tags is not None else []
        self.tags = [v if isinstance(v, str) else str(v) for v in self.tags]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Publication(NamedThing):
    """
    A publication. Uses the inherited name slot for the title.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Publication"]
    class_class_curie: ClassVar[str] = "about_me:Publication"
    class_name: ClassVar[str] = "Publication"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Publication

    name: str = None
    authors: Optional[str] = None
    venue: Optional[str] = None
    year: Optional[int] = None
    doi: Optional[str] = None
    author_role: Optional[Union[str, "AuthorRole"]] = None
    url: Optional[Union[str, URI]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self.authors is not None and not isinstance(self.authors, str):
            self.authors = str(self.authors)

        if self.venue is not None and not isinstance(self.venue, str):
            self.venue = str(self.venue)

        if self.year is not None and not isinstance(self.year, int):
            self.year = int(self.year)

        if self.doi is not None and not isinstance(self.doi, str):
            self.doi = str(self.doi)

        if self.author_role is not None and not isinstance(self.author_role, AuthorRole):
            self.author_role = AuthorRole(self.author_role)

        if self.url is not None and not isinstance(self.url, URI):
            self.url = URI(self.url)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Talk(NamedThing):
    """
    An invited talk, tutorial, or workshop. Uses the inherited name slot for the title.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Talk"]
    class_class_curie: ClassVar[str] = "about_me:Talk"
    class_name: ClassVar[str] = "Talk"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Talk

    name: str = None
    venue: Optional[str] = None
    year: Optional[int] = None
    url: Optional[Union[str, URI]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self.venue is not None and not isinstance(self.venue, str):
            self.venue = str(self.venue)

        if self.year is not None and not isinstance(self.year, int):
            self.year = int(self.year)

        if self.url is not None and not isinstance(self.url, URI):
            self.url = URI(self.url)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Teaching(NamedThing):
    """
    A teaching activity — a tutorial, workshop, course, or lecture. Uses the inherited name slot for the title.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["Teaching"]
    class_class_curie: ClassVar[str] = "about_me:Teaching"
    class_name: ClassVar[str] = "Teaching"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.Teaching

    name: str = None
    format: Optional[Union[str, "TeachingFormat"]] = None
    venue: Optional[str] = None
    year: Optional[int] = None
    url: Optional[Union[str, URI]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self.format is not None and not isinstance(self.format, TeachingFormat):
            self.format = TeachingFormat(self.format)

        if self.venue is not None and not isinstance(self.venue, str):
            self.venue = str(self.venue)

        if self.year is not None and not isinstance(self.year, int):
            self.year = int(self.year)

        if self.url is not None and not isinstance(self.url, URI):
            self.url = URI(self.url)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SkillGroup(YAMLRoot):
    """
    A named category of skills.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ABOUT_ME["SkillGroup"]
    class_class_curie: ClassVar[str] = "about_me:SkillGroup"
    class_name: ClassVar[str] = "SkillGroup"
    class_model_uri: ClassVar[URIRef] = ABOUT_ME.SkillGroup

    category: str = None
    skills: Union[str, list[str]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.category):
            self.MissingRequiredField("category")
        if not isinstance(self.category, str):
            self.category = str(self.category)

        if self._is_empty(self.skills):
            self.MissingRequiredField("skills")
        if not isinstance(self.skills, list):
            self.skills = [self.skills] if self.skills is not None else []
        self.skills = [v if isinstance(v, str) else str(v) for v in self.skills]

        super().__post_init__(**kwargs)


# Enumerations
class AuthorRole(EnumDefinitionImpl):
    """
    The nature of an author's contribution to a publication.
    """
    FIRST_AUTHOR = PermissibleValue(
        text="FIRST_AUTHOR",
        description="First (lead) author.")
    CO_LEAD = PermissibleValue(
        text="CO_LEAD",
        description="Co-lead / co-first author.")
    CO_AUTHOR = PermissibleValue(
        text="CO_AUTHOR",
        description="Contributing co-author.")
    CONSORTIUM = PermissibleValue(
        text="CONSORTIUM",
        description="Author as part of a named consortium.")

    _defn = EnumDefinition(
        name="AuthorRole",
        description="The nature of an author's contribution to a publication.",
    )

class TeachingFormat(EnumDefinitionImpl):
    """
    The kind of teaching activity.
    """
    TUTORIAL = PermissibleValue(
        text="TUTORIAL",
        description="A hands-on tutorial.")
    WORKSHOP = PermissibleValue(
        text="WORKSHOP",
        description="A workshop or training session.")
    COURSE = PermissibleValue(
        text="COURSE",
        description="A multi-session course.")
    LECTURE = PermissibleValue(
        text="LECTURE",
        description="An invited or guest lecture.")

    _defn = EnumDefinition(
        name="TeachingFormat",
        description="The kind of teaching activity.",
    )

# Slots
class slots:
    pass

slots.name = Slot(uri=SCHEMA.name, name="name", curie=SCHEMA.curie('name'),
                   model_uri=ABOUT_ME.name, domain=None, range=Optional[str])

slots.description = Slot(uri=SCHEMA.description, name="description", curie=SCHEMA.curie('description'),
                   model_uri=ABOUT_ME.description, domain=None, range=Optional[str])

slots.title = Slot(uri=ABOUT_ME.title, name="title", curie=ABOUT_ME.curie('title'),
                   model_uri=ABOUT_ME.title, domain=None, range=Optional[str])

slots.tagline = Slot(uri=ABOUT_ME.tagline, name="tagline", curie=ABOUT_ME.curie('tagline'),
                   model_uri=ABOUT_ME.tagline, domain=None, range=Optional[str])

slots.summary = Slot(uri=ABOUT_ME.summary, name="summary", curie=ABOUT_ME.curie('summary'),
                   model_uri=ABOUT_ME.summary, domain=None, range=Optional[str])

slots.github = Slot(uri=ABOUT_ME.github, name="github", curie=ABOUT_ME.curie('github'),
                   model_uri=ABOUT_ME.github, domain=None, range=Optional[Union[str, URI]])

slots.orcid = Slot(uri=ABOUT_ME.orcid, name="orcid", curie=ABOUT_ME.curie('orcid'),
                   model_uri=ABOUT_ME.orcid, domain=None, range=Optional[Union[str, URI]])

slots.linkedin = Slot(uri=ABOUT_ME.linkedin, name="linkedin", curie=ABOUT_ME.curie('linkedin'),
                   model_uri=ABOUT_ME.linkedin, domain=None, range=Optional[Union[str, URI]])

slots.mybibliography = Slot(uri=ABOUT_ME.mybibliography, name="mybibliography", curie=ABOUT_ME.curie('mybibliography'),
                   model_uri=ABOUT_ME.mybibliography, domain=None, range=Optional[Union[str, URI]])

slots.role = Slot(uri=ABOUT_ME.role, name="role", curie=ABOUT_ME.curie('role'),
                   model_uri=ABOUT_ME.role, domain=None, range=Optional[str])

slots.organization = Slot(uri=ABOUT_ME.organization, name="organization", curie=ABOUT_ME.curie('organization'),
                   model_uri=ABOUT_ME.organization, domain=None, range=Optional[str])

slots.location = Slot(uri=ABOUT_ME.location, name="location", curie=ABOUT_ME.curie('location'),
                   model_uri=ABOUT_ME.location, domain=None, range=Optional[str])

slots.start_year = Slot(uri=ABOUT_ME.start_year, name="start_year", curie=ABOUT_ME.curie('start_year'),
                   model_uri=ABOUT_ME.start_year, domain=None, range=Optional[int])

slots.end_year = Slot(uri=ABOUT_ME.end_year, name="end_year", curie=ABOUT_ME.curie('end_year'),
                   model_uri=ABOUT_ME.end_year, domain=None, range=Optional[int])

slots.highlights = Slot(uri=ABOUT_ME.highlights, name="highlights", curie=ABOUT_ME.curie('highlights'),
                   model_uri=ABOUT_ME.highlights, domain=None, range=Optional[Union[str, list[str]]])

slots.institution = Slot(uri=ABOUT_ME.institution, name="institution", curie=ABOUT_ME.curie('institution'),
                   model_uri=ABOUT_ME.institution, domain=None, range=Optional[str])

slots.degree = Slot(uri=ABOUT_ME.degree, name="degree", curie=ABOUT_ME.curie('degree'),
                   model_uri=ABOUT_ME.degree, domain=None, range=Optional[str])

slots.field = Slot(uri=ABOUT_ME.field, name="field", curie=ABOUT_ME.curie('field'),
                   model_uri=ABOUT_ME.field, domain=None, range=Optional[str])

slots.year = Slot(uri=ABOUT_ME.year, name="year", curie=ABOUT_ME.curie('year'),
                   model_uri=ABOUT_ME.year, domain=None, range=Optional[int])

slots.url = Slot(uri=ABOUT_ME.url, name="url", curie=ABOUT_ME.curie('url'),
                   model_uri=ABOUT_ME.url, domain=None, range=Optional[Union[str, URI]])

slots.repo = Slot(uri=ABOUT_ME.repo, name="repo", curie=ABOUT_ME.curie('repo'),
                   model_uri=ABOUT_ME.repo, domain=None, range=Optional[Union[str, URI]])

slots.paper = Slot(uri=ABOUT_ME.paper, name="paper", curie=ABOUT_ME.curie('paper'),
                   model_uri=ABOUT_ME.paper, domain=None, range=Optional[Union[str, URI]])

slots.tags = Slot(uri=ABOUT_ME.tags, name="tags", curie=ABOUT_ME.curie('tags'),
                   model_uri=ABOUT_ME.tags, domain=None, range=Optional[Union[str, list[str]]])

slots.funder = Slot(uri=ABOUT_ME.funder, name="funder", curie=ABOUT_ME.curie('funder'),
                   model_uri=ABOUT_ME.funder, domain=None, range=Optional[str])

slots.award_id = Slot(uri=ABOUT_ME.award_id, name="award_id", curie=ABOUT_ME.curie('award_id'),
                   model_uri=ABOUT_ME.award_id, domain=None, range=Optional[str])

slots.format = Slot(uri=ABOUT_ME.format, name="format", curie=ABOUT_ME.curie('format'),
                   model_uri=ABOUT_ME.format, domain=None, range=Optional[Union[str, "TeachingFormat"]])

slots.authors = Slot(uri=ABOUT_ME.authors, name="authors", curie=ABOUT_ME.curie('authors'),
                   model_uri=ABOUT_ME.authors, domain=None, range=Optional[str])

slots.venue = Slot(uri=ABOUT_ME.venue, name="venue", curie=ABOUT_ME.curie('venue'),
                   model_uri=ABOUT_ME.venue, domain=None, range=Optional[str])

slots.doi = Slot(uri=ABOUT_ME.doi, name="doi", curie=ABOUT_ME.curie('doi'),
                   model_uri=ABOUT_ME.doi, domain=None, range=Optional[str])

slots.author_role = Slot(uri=ABOUT_ME.author_role, name="author_role", curie=ABOUT_ME.curie('author_role'),
                   model_uri=ABOUT_ME.author_role, domain=None, range=Optional[Union[str, "AuthorRole"]])

slots.category = Slot(uri=ABOUT_ME.category, name="category", curie=ABOUT_ME.curie('category'),
                   model_uri=ABOUT_ME.category, domain=None, range=Optional[str])

slots.skills = Slot(uri=ABOUT_ME.skills, name="skills", curie=ABOUT_ME.curie('skills'),
                   model_uri=ABOUT_ME.skills, domain=None, range=Optional[Union[str, list[str]]])

slots.cV__profile = Slot(uri=ABOUT_ME.profile, name="cV__profile", curie=ABOUT_ME.curie('profile'),
                   model_uri=ABOUT_ME.cV__profile, domain=None, range=Union[dict, Profile])

slots.cV__positions = Slot(uri=ABOUT_ME.positions, name="cV__positions", curie=ABOUT_ME.curie('positions'),
                   model_uri=ABOUT_ME.cV__positions, domain=None, range=Optional[Union[Union[dict, Position], list[Union[dict, Position]]]])

slots.cV__leadership = Slot(uri=ABOUT_ME.leadership, name="cV__leadership", curie=ABOUT_ME.curie('leadership'),
                   model_uri=ABOUT_ME.cV__leadership, domain=None, range=Optional[Union[Union[dict, Leadership], list[Union[dict, Leadership]]]])

slots.cV__grants = Slot(uri=ABOUT_ME.grants, name="cV__grants", curie=ABOUT_ME.curie('grants'),
                   model_uri=ABOUT_ME.cV__grants, domain=None, range=Optional[Union[Union[dict, Grant], list[Union[dict, Grant]]]])

slots.cV__education = Slot(uri=ABOUT_ME.education, name="cV__education", curie=ABOUT_ME.curie('education'),
                   model_uri=ABOUT_ME.cV__education, domain=None, range=Optional[Union[Union[dict, Education], list[Union[dict, Education]]]])

slots.cV__projects = Slot(uri=ABOUT_ME.projects, name="cV__projects", curie=ABOUT_ME.curie('projects'),
                   model_uri=ABOUT_ME.cV__projects, domain=None, range=Optional[Union[Union[dict, Project], list[Union[dict, Project]]]])

slots.cV__skill_groups = Slot(uri=ABOUT_ME.skill_groups, name="cV__skill_groups", curie=ABOUT_ME.curie('skill_groups'),
                   model_uri=ABOUT_ME.cV__skill_groups, domain=None, range=Optional[Union[Union[dict, SkillGroup], list[Union[dict, SkillGroup]]]])

slots.cV__publications = Slot(uri=ABOUT_ME.publications, name="cV__publications", curie=ABOUT_ME.curie('publications'),
                   model_uri=ABOUT_ME.cV__publications, domain=None, range=Optional[Union[Union[dict, Publication], list[Union[dict, Publication]]]])

slots.cV__teaching = Slot(uri=ABOUT_ME.teaching, name="cV__teaching", curie=ABOUT_ME.curie('teaching'),
                   model_uri=ABOUT_ME.cV__teaching, domain=None, range=Optional[Union[Union[dict, Teaching], list[Union[dict, Teaching]]]])

slots.cV__talks = Slot(uri=ABOUT_ME.talks, name="cV__talks", curie=ABOUT_ME.curie('talks'),
                   model_uri=ABOUT_ME.cV__talks, domain=None, range=Optional[Union[Union[dict, Talk], list[Union[dict, Talk]]]])

slots.Profile_name = Slot(uri=SCHEMA.name, name="Profile_name", curie=SCHEMA.curie('name'),
                   model_uri=ABOUT_ME.Profile_name, domain=Profile, range=str)

slots.Profile_title = Slot(uri=ABOUT_ME.title, name="Profile_title", curie=ABOUT_ME.curie('title'),
                   model_uri=ABOUT_ME.Profile_title, domain=Profile, range=str)

slots.Position_role = Slot(uri=ABOUT_ME.role, name="Position_role", curie=ABOUT_ME.curie('role'),
                   model_uri=ABOUT_ME.Position_role, domain=Position, range=str)

slots.Position_organization = Slot(uri=ABOUT_ME.organization, name="Position_organization", curie=ABOUT_ME.curie('organization'),
                   model_uri=ABOUT_ME.Position_organization, domain=Position, range=str)

slots.Position_start_year = Slot(uri=ABOUT_ME.start_year, name="Position_start_year", curie=ABOUT_ME.curie('start_year'),
                   model_uri=ABOUT_ME.Position_start_year, domain=Position, range=int)

slots.Leadership_role = Slot(uri=ABOUT_ME.role, name="Leadership_role", curie=ABOUT_ME.curie('role'),
                   model_uri=ABOUT_ME.Leadership_role, domain=Leadership, range=str)

slots.Grant_name = Slot(uri=SCHEMA.name, name="Grant_name", curie=SCHEMA.curie('name'),
                   model_uri=ABOUT_ME.Grant_name, domain=Grant, range=str)

slots.Grant_role = Slot(uri=ABOUT_ME.role, name="Grant_role", curie=ABOUT_ME.curie('role'),
                   model_uri=ABOUT_ME.Grant_role, domain=Grant, range=str)

slots.Education_institution = Slot(uri=ABOUT_ME.institution, name="Education_institution", curie=ABOUT_ME.curie('institution'),
                   model_uri=ABOUT_ME.Education_institution, domain=Education, range=str)

slots.Project_name = Slot(uri=SCHEMA.name, name="Project_name", curie=SCHEMA.curie('name'),
                   model_uri=ABOUT_ME.Project_name, domain=Project, range=str)

slots.Publication_name = Slot(uri=SCHEMA.name, name="Publication_name", curie=SCHEMA.curie('name'),
                   model_uri=ABOUT_ME.Publication_name, domain=Publication, range=str)

slots.Talk_name = Slot(uri=SCHEMA.name, name="Talk_name", curie=SCHEMA.curie('name'),
                   model_uri=ABOUT_ME.Talk_name, domain=Talk, range=str)

slots.Teaching_name = Slot(uri=SCHEMA.name, name="Teaching_name", curie=SCHEMA.curie('name'),
                   model_uri=ABOUT_ME.Teaching_name, domain=Teaching, range=str)

slots.SkillGroup_category = Slot(uri=ABOUT_ME.category, name="SkillGroup_category", curie=ABOUT_ME.curie('category'),
                   model_uri=ABOUT_ME.SkillGroup_category, domain=SkillGroup, range=str)

slots.SkillGroup_skills = Slot(uri=ABOUT_ME.skills, name="SkillGroup_skills", curie=ABOUT_ME.curie('skills'),
                   model_uri=ABOUT_ME.SkillGroup_skills, domain=SkillGroup, range=Union[str, list[str]])
