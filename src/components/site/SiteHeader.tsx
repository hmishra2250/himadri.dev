import Link from "next/link";
import { hero, sections } from "@/content/site";
import { navRoutes } from "@/lib/routes";

/**
 * C1: opaque pearl on a hairline, no blur. The graphite HM mark goes home,
 * three anchors reach the home sections, the quiet Resume button reaches
 * the manifest's nav route, and a 2px graphite bar tracks scroll depth.
 */
export function SiteHeader() {
  return (
    <header className="hm-header">
      <div className="hm-wrap hm-header-inner">
        <div className="hm-header-start">
          <Link href="/" className="hm-mark" aria-label={`${hero.name}, home`}>
            <span aria-hidden="true">HM</span>
          </Link>
          <nav className="hm-anchors" aria-label="Sections">
            {sections.slice(0, 3).map((section) => (
              <a key={section.id} className="hm-quiet" href={`/#${section.id}`}>
                {section.label}
              </a>
            ))}
          </nav>
        </div>
        <nav aria-label="Pages">
          {navRoutes.map((route) => (
            <Link
              key={route.path}
              href={route.path}
              className="hm-quiet hm-quiet--outlined"
            >
              {route.label}
            </Link>
          ))}
        </nav>
      </div>
      <div className="hm-progress" aria-hidden="true">
        <span />
      </div>
    </header>
  );
}
