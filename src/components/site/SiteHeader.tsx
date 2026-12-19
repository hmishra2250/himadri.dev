import Image from "next/image";
import Link from "next/link";
import { hero, sections } from "@/content/site";
import { navRoutes } from "@/lib/routes";

export function SiteHeader() {
  return (
    <header className="hm-header">
      <div className="hm-wrap hm-header-inner">
        <Link href="/" className="hm-byline" aria-label={`${hero.name}, home`}>
          <Image
            src="/images/himadri-portrait.png"
            width={80}
            height={80}
            alt=""
            priority
          />
          {hero.name}
        </Link>
        <nav className="hm-anchors" aria-label="Sections">
          {sections.slice(0, 3).map((section) => (
            <a key={section.id} className="hm-quiet" href={`/#${section.id}`}>
              {section.label}
            </a>
          ))}
        </nav>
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
