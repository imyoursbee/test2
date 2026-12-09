"""C 문의 (TEST/checklist.md C1–C2)."""

from django.core import mail

from TEST.support import BakeryTestCase, expect, main_of, main_text, model, norm, text_of

VALID = {
    "subject": "Hello",
    "your_name": "Kim",
    "your_email": "kim@example.com",
    "purpose": "Question",
    "body": "Is the bakery open on Sunday?",
}


def submissions():
    return model("wagtailforms.FormSubmission").objects.count()


class ContactTest(BakeryTestCase):
    # 문의 폼을 채워 보내면 감사 화면이 뜨고, 보낸 문의가 저장된다 (폼 모양)
    def test_c1_form_fields(self):
        main = main_of(self.client.get("/contact-us/"))
        form = main.find("form")
        observed = {
            "labels": [text_of(label) for label in form.find_all("label")],
            "required_marks": len(form.find_all(string=lambda s: s and s.strip() == "*")),
            "options": [text_of(o) for o in form.find_all("option")],
            "help": [text_of(p) for p in form.find_all("p")],
            "email_default": (form.find("input", attrs={"type": "email"}) or {}).get("value"),
        }
        expect(self, "C1_form", observed)

    # 문의 폼을 채워 보내면 감사 화면이 뜨고, 보낸 문의가 저장된다 (보내기 · 저장 · 메일)
    def test_c1_submit(self):
        before = submissions()
        response = self.client.post("/contact-us/", VALID)
        message = mail.outbox[0] if mail.outbox else None
        observed = {
            "status": response.status_code,
            "text": main_text(response),
            "saved": submissions() - before,
            "mails": len(mail.outbox),
            "mail": None if message is None else {
                "subject": message.subject,
                "from": message.from_email,
                "to": list(message.to),
                "body": norm(message.body),
            },
        }
        expect(self, "C1_submit", observed)

    # 필수 칸이 비었거나 메일 형식이 틀리면 보내지지 않는다
    def test_c2_invalid_submissions(self):
        observed = {}
        for name, change in (("empty_body", {"body": ""}), ("bad_email", {"your_email": "not-an-email"})):
            before = submissions()
            response = self.client.post("/contact-us/", {**VALID, **change})
            observed[name] = {
                "status": response.status_code,
                "thanks": "Thanks!" in main_text(response),
                "form_again": main_of(response).find("form") is not None,
                "saved": submissions() - before,
            }
        observed["mails"] = len(mail.outbox)
        expect(self, "C2_invalid", observed)
