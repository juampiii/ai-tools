import pytest

from devflow.shared.config import LlmSettings, load_llm_settings, load_settings
from devflow.shared.errors import ConfigError

LLM_ENV = {"LLM_API_KEY": "llm-key"}
ADO_ENV = {**LLM_ENV, "ADO_ORGANIZATION": "org", "ADO_PROJECT": "proj", "ADO_PAT": "secret"}
GITHUB_ENV = {**LLM_ENV, "GITHUB_TOKEN": "gh-secret"}


def test_load_settings_applies_defaults_for_optional_variables():
    settings = load_settings(ADO_ENV)

    assert settings.llm.api_url == "http://localhost:5052/api/prompts"
    assert settings.base_branch == "develop"


def test_load_settings_defaults_to_the_ado_tracker():
    settings = load_settings(ADO_ENV)

    assert settings.tracker == "ado"


def test_load_settings_reads_all_ado_values():
    environ = {**ADO_ENV, "LLM_API_URL": "http://llm.test/api", "BASE_BRANCH": "main"}

    settings = load_settings(environ)

    assert settings.ado is not None
    assert settings.ado.organization == "org"
    assert settings.ado.project == "proj"
    assert settings.ado.pat == "secret"
    assert settings.github_token is None
    assert settings.llm == LlmSettings(api_url="http://llm.test/api", api_key="llm-key")
    assert settings.base_branch == "main"


def test_load_settings_lists_every_missing_ado_variable():
    with pytest.raises(ConfigError) as exc_info:
        load_settings({**LLM_ENV, "ADO_ORGANIZATION": "org"})

    message = str(exc_info.value)
    assert "ADO_PROJECT" in message
    assert "ADO_PAT" in message
    assert "ADO_ORGANIZATION" not in message


def test_load_settings_treats_blank_required_variable_as_missing():
    with pytest.raises(ConfigError, match="ADO_PAT"):
        load_settings({**ADO_ENV, "ADO_PAT": "   "})


def test_load_settings_reads_the_github_token_when_the_tracker_is_github():
    settings = load_settings(GITHUB_ENV, tracker="github")

    assert settings.tracker == "github"
    assert settings.github_token == "gh-secret"
    assert settings.ado is None


def test_load_settings_does_not_require_ado_variables_for_github():
    settings = load_settings(GITHUB_ENV, tracker="github")

    assert settings.tracker == "github"


def test_load_settings_requires_the_github_token_for_github():
    with pytest.raises(ConfigError, match="GITHUB_TOKEN"):
        load_settings(ADO_ENV, tracker="github")


def test_load_settings_does_not_require_the_github_token_for_ado():
    settings = load_settings(ADO_ENV, tracker="ado")

    assert settings.github_token is None


def test_load_settings_uses_default_tracker_from_the_environment():
    settings = load_settings({**GITHUB_ENV, "DEFAULT_TRACKER": "github"})

    assert settings.tracker == "github"


def test_load_settings_explicit_tracker_overrides_the_default_tracker_variable():
    environ = {**ADO_ENV, **GITHUB_ENV, "DEFAULT_TRACKER": "github"}

    settings = load_settings(environ, tracker="ado")

    assert settings.tracker == "ado"


def test_load_settings_rejects_an_unknown_default_tracker():
    with pytest.raises(ConfigError, match="jira"):
        load_settings({**ADO_ENV, "DEFAULT_TRACKER": "jira"})


def test_load_settings_requires_the_llm_api_key():
    environ = {key: value for key, value in ADO_ENV.items() if key != "LLM_API_KEY"}

    with pytest.raises(ConfigError, match="LLM_API_KEY"):
        load_settings(environ)


def test_load_llm_settings_defaults_the_url_without_requiring_any_tracker_variable():
    assert load_llm_settings(LLM_ENV) == LlmSettings(
        api_url="http://localhost:5052/api/prompts", api_key="llm-key"
    )


def test_load_llm_settings_reads_the_environment_variables():
    environ = {"LLM_API_URL": " http://llm.test/api ", "LLM_API_KEY": " llm-key "}

    assert load_llm_settings(environ) == LlmSettings(
        api_url="http://llm.test/api", api_key="llm-key"
    )


def test_load_llm_settings_treats_a_blank_api_key_as_missing():
    with pytest.raises(ConfigError, match="LLM_API_KEY"):
        load_llm_settings({"LLM_API_KEY": "   "})


def test_load_settings_without_the_llm_key_is_allowed_when_it_is_not_required():
    environ = {"GITHUB_TOKEN": "token"}

    settings = load_settings(environ, tracker="github", require_llm=False)

    assert settings.llm.api_key == ""


def test_load_settings_still_requires_the_llm_key_by_default():
    with pytest.raises(ConfigError, match="LLM_API_KEY"):
        load_settings({"GITHUB_TOKEN": "token"}, tracker="github")
