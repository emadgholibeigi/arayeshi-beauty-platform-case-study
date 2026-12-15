import { JsonCreateForm } from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Category = {
  id: string;
  code: string;
  slug: string;
  name_fa: string;
  name_en: string;
  parent: string | null;
  parent_code: string | null;
  path: string;
  depth: number;
  product_count: number;
  source: string;
};

type Attribute = {
  id: string;
  category: string;
  code: string;
  label_fa: string;
  label_en: string;
  data_type: string;
  required_for_publish: boolean;
  enum_options: unknown[];
  schema_version: number;
};

export default async function TaxonomyPage() {
  const [categories, attributes] = await Promise.all([
    getConsoleApi<Category[]>("/console/catalog/taxonomy/"),
    getConsoleApi<Attribute[]>("/console/catalog/attributes/"),
  ]);
  const defaultCategory = categories?.find((item) => item.code === "lipstick");
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">TAXONOMY GOVERNANCE</span>
          <h1>درخت و Schema Editor</h1>
          <p>closure path، وراثت ویژگی و publish gate هر خانواده محصول.</p>
        </div>
        <span className="badge good">{categories?.length ?? 0} گره</span>
      </header>
      <section className="taxonomy-layout">
        <div className="taxonomy-tree">
          {(categories ?? []).map((category) => (
            <article
              key={category.id}
              style={{ marginInlineStart: category.depth * 12 }}
            >
              <span>{category.depth}</span>
              <div>
                <strong>{category.name_fa}</strong>
                <small>
                  {category.code} · {category.path}
                </small>
              </div>
              <b>{category.product_count}</b>
            </article>
          ))}
        </div>
        <div className="attribute-board">
          <h2>قواعد ویژگی</h2>
          {(attributes ?? []).map((attribute) => (
            <article key={attribute.id}>
              <div>
                <strong>{attribute.label_fa}</strong>
                <code>{attribute.code}</code>
              </div>
              <span>{attribute.data_type}</span>
              <span
                className={
                  "badge " + (attribute.required_for_publish ? "good" : "muted")
                }
              >
                {attribute.required_for_publish ? "اجباری" : "اختیاری"}
              </span>
            </article>
          ))}
        </div>
      </section>
      {defaultCategory ? (
        <JsonCreateForm
          title="افزودن قاعده Attribute"
          endpoint="/console/catalog/attributes/"
          initialValue={{
            category: defaultCategory.id,
            code: "new_attribute",
            label_fa: "ویژگی جدید",
            label_en: "New attribute",
            data_type: "text",
            unit_code: "",
            required_for_publish: false,
            sensitive: false,
            filterable: true,
            searchable: true,
            enum_options: [],
            validation_rules: {},
            schema_version: 1,
          }}
        />
      ) : null}
    </>
  );
}
