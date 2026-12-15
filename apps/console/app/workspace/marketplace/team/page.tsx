import { JsonCreateForm } from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Member = {
  id: string;
  user: string;
  role: string;
  warehouse_scopes: string[];
  active: boolean;
  accepted_at: string | null;
};
type Warehouse = { id: string; code: string; name: string; status: string };

export default async function SellerTeamPage() {
  const [members, warehouses] = await Promise.all([
    getConsoleApi<Member[]>("/seller/members/"),
    getConsoleApi<Warehouse[]>("/seller/warehouses/"),
  ]);
  if (!members || !warehouses)
    return (
      <section className="catalog-console-empty">
        <h1>مدیریت تیم فقط برای مالک یا مدیر فروشنده است.</h1>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">LEAST PRIVILEGE TEAM</span>
          <h1>تیم، نقش و دامنهٔ انبار</h1>
          <p>هر عضو نقش حداقلی و در صورت نیاز فهرست دقیق انبارهای مجاز دارد.</p>
        </div>
      </header>
      <section className="marketplace-queue">
        <JsonCreateForm
          title="افزودن یا به‌روزرسانی عضو"
          endpoint="/seller/members/"
          initialValue={{
            user_id: "",
            role: "inventory",
            warehouse_scopes: [],
          }}
        />
        <article>
          <h2>شناسهٔ انبارهای قابل تخصیص</h2>
          <div className="capability-list">
            {warehouses.map((warehouse) => (
              <code key={warehouse.id}>
                {warehouse.code} · {warehouse.name} · {warehouse.id}
              </code>
            ))}
          </div>
        </article>
        {members.map((member) => (
          <article key={member.id}>
            <div className="queue-heading">
              <div>
                <h2>{member.role}</h2>
                <code>{member.user}</code>
              </div>
              <b>{member.active ? "active" : "revoked"}</b>
            </div>
            <small>
              دامنه انبار: {member.warehouse_scopes.join("، ") || "همه طبق نقش"}
            </small>
          </article>
        ))}
      </section>
    </>
  );
}
