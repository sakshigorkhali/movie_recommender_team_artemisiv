"""movie_recommender_team_artemisIV.

A short description of the project.
"""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("movie_recommender_team_artemisiv")
except PackageNotFoundError:
    __version__ = "0.0.0+unknown"

__author__ = "ArthemisIV"
__email__ = "sgorkhal@depaul.edu"

__all__ = ["__version__", "__author__", "__email__"]
