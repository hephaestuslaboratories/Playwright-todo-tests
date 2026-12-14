import os
from playwright.sync_api import Page, expect

BASE_URL = os.environ.get("BASE_URL", "http:localhost:8080")


def add_rule(page: Page, name, source, port, action="Allow"):
    page.get_by_placeholder("Rule name").fill(name)
    page.get_by_placeholder("Source IP").fill(source)
    page.get_by_placeholder("Port").fill(port)
    page.locator("#action").select_option(action)
    page.get_by_role("button", name="Add rule").click()


def test_add_rule(page: Page):
    page.goto(BASE_URL)
    add_rule(page, "Allow SSH from admin PC", "10.0.0.5", "22")
    expect(page.get_by_test_id("rule-row")).to_have_count(1)
    expect(page.get_by_test_id("rule-count")).to_have_text("1 rule")


def test_delete_rule(page: Page):
    page.goto(BASE_URL)
    add_rule(page, "Allow web traffic", "0.0.0.0", "443")
    add_rule(page, "Block Telnet", "0.0.0.0", "23", "Deny")
    page.get_by_test_id("rule-row").filter(has_text="Block Telnet").get_by_role("button", name="Delete").click()
    expect(page.get_by_test_id("rule-row")).to_have_count(1)
    expect(page.get_by_test_id("rule-count")).to_have_text("1 rule")


def test_invalid_port_rejected(page: Page):
    page.goto(BASE_URL)
    add_rule(page, "Bad rule", "10.0.0.5", "70000")
    expect(page.get_by_test_id("error")).to_have_text("Invalid port")
    expect(page.get_by_test_id("rule-row")).to_have_count(0)
