/** C19: product decisions and their observed results, stacked on small screens. */
export function CaseDecisions({
  items,
}: {
  items: readonly {
    label: string;
    title: string;
    decision: string;
    result: string;
  }[];
}) {
  return (
    <div className="hm-case-decisions">
      {items.map((item) => (
        <section className="hm-case-decision" key={item.label}>
          <span className="hm-label hm-section-index">{item.label}</span>
          <h3 className="hm-h3">{item.title}</h3>
          <p className="hm-body">{item.decision}</p>
          <p className="hm-body hm-case-result">{item.result}</p>
        </section>
      ))}
    </div>
  );
}
