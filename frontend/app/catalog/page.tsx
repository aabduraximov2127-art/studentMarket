export default function CatalogPage() {
  return (
    <div className="mx-auto max-w-6xl px-4 py-10 md:px-8">
      <h1 className="font-display text-4xl font-extrabold">Katalog</h1>
      <p className="mt-2 text-ink/70 dark:text-paper/70">
        Filtr, qidiruv va pagination — Marketplace bosqichida.
      </p>
      <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {Array.from({ length: 6 }).map((_, i) => (
          <div key={i} className="bento h-48 animate-pulse bg-ink/5 dark:bg-paper/5" />
        ))}
      </div>
    </div>
  );
}
