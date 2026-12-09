"""Keep search history when jumping straight from Wagtail 2.16 to 8.1.

Wagtail 6.0 moved the search Query / QueryDailyHits models from wagtailsearch to
wagtail.contrib.search_promotions. The copy step (wagtailsearchpromotions 0004_copy_queries)
became a no-op in 6.0 because it assumes projects already ran it on Wagtail 5. A one-shot
2.16 -> 8.1 upgrade never runs Wagtail 5, so wagtailsearch 0008 would drop the old tables
with their rows. This migration does that copy, after the new tables exist and before the
old ones are removed. On a fresh database the old tables are empty and nothing is copied.
"""

from django.db import migrations


def copy_queries(apps, schema_editor):
    connection = schema_editor.connection
    tables = set(connection.introspection.table_names())
    old_query, old_hits = "wagtailsearch_query", "wagtailsearch_querydailyhits"
    new_query, new_hits = "wagtailsearchpromotions_query", "wagtailsearchpromotions_querydailyhits"
    if not {old_query, new_query} <= tables:
        return
    quote = connection.ops.quote_name
    with connection.cursor() as cursor:
        cursor.execute(f"SELECT COUNT(*) FROM {quote(new_query)}")
        if cursor.fetchone()[0]:
            return  # already copied (e.g. by Wagtail 5's 0004_copy_queries)
        cursor.execute(
            f"INSERT INTO {quote(new_query)} (id, query_string) "
            f"SELECT id, query_string FROM {quote(old_query)}"
        )
        if {old_hits, new_hits} <= tables:
            cursor.execute(
                f"INSERT INTO {quote(new_hits)} (id, query_id, date, hits) "
                f"SELECT id, query_id, date, hits FROM {quote(old_hits)}"
            )


class Migration(migrations.Migration):

    dependencies = [
        ("base", "0007_alter_formfield_choices_and_more"),
        ("wagtailsearch", "0007_delete_editorspick"),
        ("wagtailsearchpromotions", "0003_query_querydailyhits"),
    ]

    run_before = [
        ("wagtailsearch", "0008_remove_query_and_querydailyhits_models"),
        ("wagtailsearchpromotions", "0006_reset_query_sequence"),
    ]

    operations = [
        migrations.RunPython(copy_queries, migrations.RunPython.noop),
    ]
