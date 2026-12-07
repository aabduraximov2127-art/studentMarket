export type Paginated<T> = {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
};

export type ApiError = {
  code: string;
  message: string;
  field_errors: Record<string, string[]>;
};

export type Product = {
  id: string;
  title: string;
  price: string;
  status: string;
  listing_type: string;
  region: string;
};
