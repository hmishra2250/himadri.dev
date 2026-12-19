import Image from "next/image";

export type DocumentPage = { src: string; width: number; height: number };

/**
 * A document's pages as images on a pearl-warm figure, square on a hairline,
 * so the window scrolls naturally. The page head carries the download.
 */
export function DocumentPages({
  label,
  pages,
  href,
  preview,
}: {
  label: string;
  href: string;
  preview: string;
  pages: readonly DocumentPage[];
}) {
  return (
    <figure className="hm-doc">
      <a href={href} aria-label={preview} title={preview}>
        {pages.map((page, index) => (
          <Image
            key={page.src}
            src={page.src}
            width={page.width}
            height={page.height}
            sizes="(max-width: 900px) 100vw, 620px"
            priority={index === 0}
            alt={
              pages.length > 1
                ? `${label}, page ${index + 1} of ${pages.length}`
                : label
            }
          />
        ))}
      </a>
    </figure>
  );
}
