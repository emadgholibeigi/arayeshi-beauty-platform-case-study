export default function AccessDenied() {
  return (
    <main className="denied">
      <div className="mark">آ</div>
      <span className="eyebrow">DENY BY DEFAULT</span>
      <h1>فضای کاری برای این حساب فعال نیست</h1>
      <p>
        حساب شما معتبر است، اما نقش سازمانی یا فروشندگی تأییدشده ندارد. از مدیر
        دسترسی درخواست نقش و دامنه کنید.
      </p>
      <a href="http://localhost:3000/account">بازگشت به حساب کاربری</a>
    </main>
  );
}
