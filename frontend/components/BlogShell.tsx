import Link from "next/link";
import type { ReactNode } from "react";
import { LegalFooter } from "./LegalLayout";
import { LogoMark } from "./Logo";
import { SITE_URL } from "@/lib/site";
import { categories } from "@/lib/blog";

/** Shared, minimal shell for /blog routes — same visual language as the
 *  documentation and SEO landing pages, no new design system. */
export default function BlogShell({ children, breadcrumb }: { children: ReactNode; breadcrumb?: ReactNode }) {
  return (
    <>
      <header
        style={{
          position: "sticky", top: 0, zIndex: 10,
          background: "var(--surface, #fff)",
          borderBottom: "1px solid var(--border, #e5e7eb)",
        }}
      >
        <div style={{ maxWidth: 860, margin: "0 auto", padding: "14px 24px", display: "flex", alignItems: "center", justifyContent: "space-between", gap: 16 }}>
          <Link href="/" className="brand" style={{ color: "var(--text)", fontSize: 17 }}>
            <LogoMark size={26} withWordmark />
          </Link>
          <nav aria-label="Blog navigation" style={{ display: "flex", flexWrap: "wrap", gap: 16, fontSize: 13 }}>
            <Link href="/blog" style={{ color: "var(--muted)", textDecoration: "none" }}>Blog</Link>
            {categories().map((c) => (
              <Link key={c.slug} href={`/blog/category/${c.slug}`} style={{ color: "var(--muted)", textDecoration: "none" }}>
                {c.label}
              </Link>
            ))}
            <Link href="/docs" style={{ color: "var(--muted)", textDecoration: "none" }}>Docs</Link>
          </nav>
        </div>
      </header>
      <main id="main-content" style={{ maxWidth: 860, margin: "0 auto", padding: "48px 24px 96px" }}>
        {breadcrumb ? (
          <nav aria-label="Breadcrumb" style={{ fontSize: 13, color: "var(--muted)", marginBottom: 24 }}>
            {breadcrumb}
          </nav>
        ) : null}
        {children}
      </main>
      <LegalFooter />
    </>
  );
}

export const BLOG_URL = `${SITE_URL}/blog`;
