# Website Sales Assistant

A sales assistant for an enquiry form or a WhatsApp thread. It asks for the missing field instead of guessing a budget.

Qualify a website or WhatsApp enquiry against your services, budget, and timeline.

## Features

- Service, budget, and timeline are required before a lead is qualified.
- A service you do not sell is unqualified.
- A budget under your minimum is unqualified.
- A timeline past your window is nurture, not a fake yes.

## Quick start

```bash
python website_sales_assistant.py
python test_website_sales_assistant.py
```

## Example

```python
from website_sales_assistant import qualify
print(qualify('service: website\nbudget: 5000\ntimeline: 6', {'services':['website'],'min_budget':2000,'max_weeks':12})['status'])
```

## How it fits together

The message is read as labeled lines. Missing labels produce a question that names those labels. Qualification uses only the criteria dictionary you pass in.

## Limits

This does not send a WhatsApp message or write to a CRM. Connect it to the inbox after the status is the one you want.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
