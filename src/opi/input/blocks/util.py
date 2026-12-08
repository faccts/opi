from collections import UserDict
from collections.abc import Iterable
from functools import cache
from pathlib import Path
from textwrap import indent
from types import UnionType
from typing import Annotated, Any, Literal, Self, Union, get_args, get_origin

from pydantic import BaseModel, ConfigDict, conlist, model_validator

__all__ = (
    "CaseInsensitiveLiteralModel",
    "IndexedNumList",
    "InputString",
    "InputFilePath",
    "NumList",
    "NoCaseDict",
    "BLOCK_INDENT",
    "NESTED_INDENT",
    "format_option",
    "format_sub_block",
    "SubBlock",
)

# > Indentation of the options of a block in the ORCA input file
BLOCK_INDENT = " " * 4
# > Indentation of nested lines relative to their parent line
NESTED_INDENT = " " * 2


def format_option(key: str, value: str) -> str:
    """
    Format one option of a block for the ORCA input file.

    Values write their lines relative to column 0. All lines get the indentation of the block's
    options, so a value that spans several lines only adds its own nesting. Trailing whitespace
    is removed from every line.

    Parameters
    ----------
    key : str
        Name of the option.
    value : str
        Value of the option, possibly spanning several lines.

    Returns
    -------
    str
        The option as lines of the ORCA input file, ending with a newline.
    """
    first, *rest = value.split("\n")
    lines = [f"{key} {first}", *rest]
    return "".join(f"{BLOCK_INDENT}{line}".rstrip() + "\n" for line in lines)


def format_sub_block(items: Iterable[object], *, end: bool = True) -> str:
    """
    Format a sub-block that starts on the line after its option name, one item per line.

    Parameters
    ----------
    items : Iterable[object]
        Items of the sub-block, each written as `str(item)`.
    end : bool, default: True
        Whether to close the sub-block with `end`.

    Returns
    -------
    str
        The value of the option, relative to column 0.
    """
    lines = ["", *(indent(str(item), NESTED_INDENT) for item in items)]
    if end:
        lines.append("end")
    return "\n".join(lines)


def _collect_literal_strings(annotation: Any) -> list[str]:
    """
    Collect the string values of all `Literal`s in a type annotation.

    Descends into unions, `Annotated`, the item type of lists, tuples, and sets, and the key type
    of dicts, so that the items of a list of `Literal`s are matched as well.

    Parameters
    ----------
    annotation : Any
        Type annotation of a pydantic field.

    Returns
    -------
    list[str]
        The string values of the `Literal`s found, in order of appearance.
    """
    origin = get_origin(annotation)
    if origin is Literal:
        return [arg for arg in get_args(annotation) if isinstance(arg, str)]
    if origin is Annotated:
        return _collect_literal_strings(get_args(annotation)[0])
    if origin in (Union, UnionType, list, tuple, set, frozenset):
        return [value for arg in get_args(annotation) for value in _collect_literal_strings(arg)]
    if origin is dict:
        return _collect_literal_strings(get_args(annotation)[0])
    return []


def _normalize_literal_case(lookup: dict[str, str], value: Any) -> Any:
    """
    Map a string, the strings in a list, tuple, or set, or the string keys of a dict onto the
    matching `Literal` values.

    Parameters
    ----------
    lookup : dict[str, str]
        Lowercased `Literal` value mapped onto the `Literal` value as defined.
    value : Any
        Value given for the field.

    Returns
    -------
    Any
        `value` with every string replaced by its matching `Literal` value, if any.
    """
    if not lookup:
        return value
    if isinstance(value, str):
        return lookup.get(value.lower(), value)
    if isinstance(value, list | tuple | set | frozenset):
        return type(value)(_normalize_literal_case(lookup, item) for item in value)
    if isinstance(value, dict):
        return {_normalize_literal_case(lookup, key): item for key, item in value.items()}
    return value


@cache
def _literal_lookup(model: type[BaseModel], field_name: str) -> dict[str, str]:
    """
    Map the lowercased `Literal` string values of a model field onto their exact spelling.

    Parameters
    ----------
    model : type[BaseModel]
        Model class that defines the field.
    field_name : str
        Name of the field.

    Returns
    -------
    dict[str, str]
        Lowercased `Literal` value mapped onto the `Literal` value as defined.
    """
    field = model.model_fields.get(field_name)
    if field is None:
        return {}
    return {value.lower(): value for value in _collect_literal_strings(field.annotation)}


class CaseInsensitiveLiteralModel(BaseModel):
    """
    Base model whose `Literal` fields accept string values in any casing, as ORCA does.

    A string given for a field whose annotation contains a `Literal` is mapped
    case-insensitively onto the matching `Literal` value, e.g. "Direct" onto "direct". The same
    applies to the items of a list, tuple, or set of `Literal`s.
    Strings that match no `Literal` value are passed on unchanged, so that pydantic
    validates them against the rest of the annotation.

    Values are mapped and validated both on construction and on assignment.
    On construction, the mapping is done by a model validator, so that it precedes all field
    validators, including the field-specific "before" validators of subclasses.
    On assignment, pydantic validates the assigned value on its own, so `__setattr__()` maps it
    before it is validated.
    """

    model_config = ConfigDict(validate_assignment=True)

    def __setattr__(self, name: str, value: Any) -> None:
        """
        Map a string value case-insensitively onto the matching `Literal` value of the field,
        then assign and validate it.

        Parameters
        ----------
        name : str
            Name of the attribute.
        value : Any
            Value to assign.
        """
        value = _normalize_literal_case(_literal_lookup(type(self), name), value)
        super().__setattr__(name, value)

    @model_validator(mode="before")
    @classmethod
    def normalize_literal_case(cls, data: Any) -> Any:
        """
        Map string values case-insensitively onto the matching `Literal` value of their field.

        Parameters
        ----------
        data : Any
            Input data of the model, usually a dict mapping field names onto values.

        Returns
        -------
        Any
            `data` with every string value replaced by its matching `Literal` value, if any.
        """
        if not isinstance(data, dict):
            return data
        normalized = dict(data)
        for field_name, value in data.items():
            if isinstance(field_name, str):
                lookup = _literal_lookup(cls, field_name)
                normalized[field_name] = _normalize_literal_case(lookup, value)
        return normalized


class InputFilePath(BaseModel):
    """
    Class to model file paths inside block inputs. Main purpose is to override str function.

    Attributes
    ----------
    file: Path
        Path to the file of type `Path`.
    """

    model_config = ConfigDict(arbitrary_types_allowed=True)
    file: Path

    def __str__(self) -> str:
        return '"' + str(self.file) + '"'

    @classmethod
    def from_string(cls, path: str) -> Self:
        """
        Parameters
        ----------
        path : str
        """
        return cls(file=Path(path))


class InputString(BaseModel):
    """
    Class to model strings inside block inputs. Main purpose is to override the str function.

    Attributes
    ----------
    string: str
        String to be stored.
    """

    string: str

    def __str__(self) -> str:
        return f'"{self.string}"'


class NumList(BaseModel):
    """
    Class to format integer or float lists for orca inp files

    Attributes
    ----------
    numlist : list[int] | list[float]
        Stores list of integers or floats
    """

    numlist: conlist(int) | conlist(float)  # type: ignore

    def __init__(self, numlist: list[int] | list[float]) -> None:
        super().__init__(numlist=numlist)

    def __str__(self) -> str:
        return ",".join(map(str, self.numlist))

    @classmethod
    def from_string(cls, inp: str) -> "NumList":
        """
        Converts a string of comma separated values into `NumList` instance.

        Parameters
        ----------
        inp : str
        """
        if not inp or inp.strip() == "":
            return NumList([])

        # Split and clean the string
        items = [item.strip() for item in inp.split(",") if item.strip()]

        if not items:
            return NumList([])

        # Check if any item contains a decimal point or needs float conversion
        needs_float = False
        parsed_values: list[int | float] = []

        for item in items:
            try:
                # Try to convert to float first
                float_val = float(item)

                # Check if it's actually an integer
                if float_val.is_integer() and "." not in item:
                    parsed_values.append(int(float_val))
                else:
                    parsed_values.append(float_val)
                    needs_float = True

            except ValueError:
                raise ValueError(f"Cannot convert '{item}' to a number")

        # If any float was found, convert all to float
        if needs_float:
            return NumList([float(val) for val in parsed_values])
        else:
            return NumList(parsed_values)


class IndexedNumList(BaseModel):
    """
    Class to model indexed array options of ORCA blocks, written as one ``name[index]=values`` line
    per index, e.g. ``CoreOrb[0]=0,3`` and ``CoreOrb[1]=0,1`` (``%mdci``) for the two spin
    channels. `BlockABC.format_orca()` writes the lines.

    Attributes
    ----------
    values : dict[int, NumList]
        Comma separated values per index.
    """

    values: dict[int, NumList]

    @classmethod
    def from_mapping(
        cls, mapping: "dict[int, int | float | list[int] | list[float] | NumList]", /
    ) -> "IndexedNumList":
        """
        Create the indexed array from a mapping of index to a single value or a list of values.

        Parameters
        ----------
        mapping : dict[int, int | float | list[int] | list[float] | NumList]
        """
        values: dict[int, NumList] = {}
        for index, value in mapping.items():
            if isinstance(value, NumList):
                values[index] = value
            elif isinstance(value, list):
                values[index] = NumList(value)
            else:
                values[index] = NumList([value])
        return cls(values=values)

    def format_lines(self, name: str, /) -> str:
        """
        Format the indexed array as block lines ``name[index]=values``.

        Parameters
        ----------
        name : str
            Name of the option.
        """
        return "".join(
            f"{BLOCK_INDENT}{name}[{index}]={value}\n" for index, value in self.values.items()
        )


class NoCaseDict(UserDict[str, str]):
    """
    A dictionary whose keys are case-insensitive.
    This only applies for string-like keys.
    """

    def __getitem__(self, key: str) -> str:
        """
        Retrieve a value from the dictionary.

        Parameters
        ----------
        key: str
            Key of entry to be fetched.

        Returns
        -------
        str
            Value of entry.

        Raises
        ------
        TypeError
            If the key is not a string.

        KeyError
            If attribute with given name does not exist.

        """
        if not isinstance(key, str):
            raise TypeError(f"Key must be of type string, got {type(key)}")
        key = self._norm_key(key)
        return self.data[key]

    def __setitem__(self, key: str, value: str) -> None:
        """
        Set a value in the dictionary.

        Parameters
        ----------
        key: str
            Key of entry
        value: str
            Value of entry to be set

        Raises
        -------
        TypeError
            If key or value is not a string.

        """
        if not isinstance(key, str):
            raise TypeError(f"Key must be of type string, got {type(key)}")
        if not isinstance(value, str):
            raise TypeError(f"Value must be of type string, got {type(value)}")
        key = self._norm_key(key)
        self.data[key] = value

    def __delitem__(self, key: str) -> None:
        """
        Delete an item from the dictionary.

        Parameters
        ----------
        key: str
        Name of entry to be deleted.

        Returns
        -------
        None

        Raises
        -------
        KeyError
            If key does not exist in dictionary.

        TypeError
            If the key is not a string.

        """
        if not isinstance(key, str):
            raise TypeError(f"Key must be of type string, got {type(key)}")
        key = self._norm_key(key)
        del self.data[key]

    def __contains__(self, key: Any) -> bool:
        """
        Check if a key exists in the dictionary.

        Parameters
        ----------
        key: Any
            Key of entry

        Returns
        -------
        bool
            True if key exists in the dictionary. False otherwise.

        Raises
        ------
        TypeError
            If the key is not a string.

        """
        if not isinstance(key, str):
            raise TypeError(f"Key must be of type string, got {type(key)}")
        key = self._norm_key(key)
        return key in self.data

    def _norm_key(self, key: str, /) -> str:
        """
        Normalize key to lower case.

        Parameters
        ----------
        key: str
            Key of entry

        Returns
        -------
        str
            Normalized key.

        """
        return key.lower().strip()


class SubBlock(CaseInsensitiveLiteralModel):
    """
    Sub-block within an input block, written as ``<name> <key> <value> ... end``.

    Fields with value None are omitted.
    """

    model_config = ConfigDict(use_attribute_docstrings=True)

    def __str__(self) -> str:
        s = " ".join(
            f"{key} {str(value)}" for key, value in self.__dict__.items() if value is not None
        )
        return s + " end"

    @classmethod
    def from_dict(cls, entries: dict[str, Any]) -> Self:
        """
        Parameters
        ----------
        entries : dict[str | Any]
        """
        filtered_data = {k: v for k, v in entries.items() if k in cls.model_fields.keys()}
        return cls.model_validate(filtered_data)
