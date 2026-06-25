---
description: 'Build pages and apps with @EdisonInternational/sce-ui components. USE FOR: composing pages with SCE layout, GlobalHeader, GlobalFooter, Banner, Table, Cards, forms, dashboards. Automatically invoked when the user mentions sce-ui components or asks to build UI in a project that has sce-ui installed.'
license: Proprietary
metadata:
    github-path: skills/use-sce-ui
    github-ref: refs/tags/v0.4.4
    github-repo: https://github.com/EdisonInternational/sce-ui
    github-tree-sha: c7957276a4becdd744ed094a5c8751416aa08bea
name: use-sce-ui
---
# Using @EdisonInternational/sce-ui Components

All imports come from `@EdisonInternational/sce-ui`.

## Available Components

### Layout

- `GlobalHeader` — Site header (variants: `solid`, `transparent`)
- `GlobalFooter` — Corporate footer with language selector, nav columns, external links, social, legal
- `Banner` — Inline welcome/contextual message card (variants: `default`, `gradient`, `primary`, `brand`)
- `Container` — Max-width centered wrapper
- `Section` — Page section with vertical padding
- `Stack` — Vertical flex with gap (`xs`, `sm`, `md`, `lg`, `xl`)

### Data Entry

- `Input`, `Textarea`, `Select`, `Checkbox`, `RadioGroup`, `Switch`, `DatePicker`, `DateRangePicker`, `Slider`
- `Label` — Always pair with inputs

### Data Display

- `Table`, `TableHeader`, `TableBody`, `TableRow`, `TableHead`, `TableCell`, `TableFooter`, `TableCaption`
- `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent`
- `Badge`, `Avatar`, `Separator`, `Skeleton`

### Navigation

- `Tabs`, `TabsList`, `TabsTrigger`, `TabsContent`
- `Breadcrumb`, `DropdownMenu`, `MegaMenu`

### Feedback

- `Dialog`, `Toast` (via `useToast` hook), `Tooltip`, `Progress`, `Alert`

### Actions

- `Button` (variants: `default`, `secondary`, `tertiary`, `brand`, `outline`, `ghost`, `link`, `destructive`)
- `Toggle`

---

## GlobalHeader

### Solid (standard pages)

```tsx
import {
  GlobalHeader,
  GlobalHeaderLogo,
  GlobalHeaderNav,
  GlobalHeaderNavItem,
  GlobalHeaderActions,
  GlobalHeaderSearch,
  GlobalHeaderAvatar,
} from "@EdisonInternational/sce-ui"
;<GlobalHeader variant="solid">
  <GlobalHeaderLogo elevated href="/" />
  <GlobalHeaderNav>
    <GlobalHeaderNavItem href="/residential" selected>
      Residential
    </GlobalHeaderNavItem>
    <GlobalHeaderNavItem href="/business">Business</GlobalHeaderNavItem>
  </GlobalHeaderNav>
  <GlobalHeaderActions>
    <GlobalHeaderSearch />
    <GlobalHeaderAvatar notificationCount={3} />
  </GlobalHeaderActions>
</GlobalHeader>
```

**Rules:**

- `elevated` on `GlobalHeaderLogo` = yellow box overlapping header. Use ONLY with `variant="solid"`.
- Without `elevated` = inline white logo. Use ONLY with `variant="transparent"`.

### Transparent (hero image overlay)

Only use when the header overlays a full-bleed background image:

```tsx
<div className="min-h-[500px] bg-cover bg-center" style={{ backgroundImage: "url('/hero.jpg')" }}>
  <GlobalHeader variant="transparent">
    <GlobalHeaderLogo href="/" />
    {/* NO elevated prop */}
  </GlobalHeader>
  <div className="px-8 py-16 text-white">
    <h1>Hero content</h1>
  </div>
</div>
```

---

## Banner

An **inline card-like** component for welcome messages. NOT a full-bleed hero.

```tsx
import { Banner, BannerContent, BannerTitle, BannerDescription } from "@EdisonInternational/sce-ui"
;<Banner variant="gradient" size="lg">
  <BannerContent>
    <BannerTitle>Welcome back, Jordan</BannerTitle>
    <BannerDescription>Your account is up to date.</BannerDescription>
  </BannerContent>
</Banner>
```

| Variant    | Appearance                                             |
| ---------- | ------------------------------------------------------ |
| `default`  | Gray background                                        |
| `gradient` | Light warm gradient (recommended for welcome messages) |
| `primary`  | SCE blue, white text                                   |
| `brand`    | SCE yellow                                             |

---

## Button

| Variant       | Use for               | Appearance                       |
| ------------- | --------------------- | -------------------------------- |
| `default`     | Primary CTAs          | Yellow/gold gradient, black text |
| `secondary`   | Secondary actions     | Blue border, blue text, white bg |
| `tertiary`    | Minimal actions       | Text only                        |
| `brand`       | Brand emphasis        | Solid SCE yellow                 |
| `outline`     | Neutral secondary     | Gray border                      |
| `ghost`       | Icon buttons, toolbar | No background                    |
| `link`        | Inline links          | Underlined text                  |
| `destructive` | Delete/danger actions | Red                              |

**Rule:** Buttons at the same visual level (e.g., cards in a row) should use the SAME variant.

```tsx
import { Button } from "@EdisonInternational/sce-ui"

<Button variant="default" size="lg">Pay Bill</Button>
<Button variant="secondary">View Details</Button>
```

---

## Table + TanStack React Table

The `Table` component handles styling (teal headers, sort arrows, dashed borders). For sorting, filtering, pagination — pair with `@tanstack/react-table`:

```bash
npm install @tanstack/react-table
```

```tsx
import { useState } from "react"
import {
  useReactTable,
  getCoreRowModel,
  getSortedRowModel,
  getFilteredRowModel,
  flexRender,
  createColumnHelper,
  type SortingState,
} from "@tanstack/react-table"
import {
  Table,
  TableHeader,
  TableBody,
  TableHead,
  TableRow,
  TableCell,
  Input,
} from "@EdisonInternational/sce-ui"

const columnHelper = createColumnHelper<Payment>()
const columns = [
  columnHelper.accessor("date", { header: "Date" }),
  columnHelper.accessor("description", { header: "Description" }),
  columnHelper.accessor("amount", {
    header: "Amount",
    cell: (info) => `$${info.getValue().toFixed(2)}`,
  }),
]

function PaymentsTable({ data }: { data: Payment[] }) {
  const [sorting, setSorting] = useState<SortingState>([])
  const [globalFilter, setGlobalFilter] = useState("")

  const table = useReactTable({
    data,
    columns,
    state: { sorting, globalFilter },
    onSortingChange: setSorting,
    onGlobalFilterChange: setGlobalFilter,
    getCoreRowModel: getCoreRowModel(),
    getSortedRowModel: getSortedRowModel(),
    getFilteredRowModel: getFilteredRowModel(),
  })

  return (
    <>
      <Input
        value={globalFilter}
        onChange={(e) => setGlobalFilter(e.target.value)}
        placeholder="Search…"
        className="mb-4 max-w-sm"
      />
      <Table>
        <TableHeader>
          {table.getHeaderGroups().map((hg) => (
            <TableRow key={hg.id}>
              {hg.headers.map((header) => {
                const sorted = header.column.getIsSorted()
                return (
                  <TableHead
                    key={header.id}
                    sortDirection={sorted || null}
                    onSort={
                      header.column.getCanSort() ? () => header.column.toggleSorting() : undefined
                    }
                  >
                    {flexRender(header.column.columnDef.header, header.getContext())}
                  </TableHead>
                )
              })}
            </TableRow>
          ))}
        </TableHeader>
        <TableBody>
          {table.getRowModel().rows.map((row) => (
            <TableRow key={row.id}>
              {row.getVisibleCells().map((cell) => (
                <TableCell key={cell.id}>
                  {flexRender(cell.column.columnDef.cell, cell.getContext())}
                </TableCell>
              ))}
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </>
  )
}
```

---

## GlobalFooter

```tsx
import {
  GlobalFooter,
  GlobalFooterTop,
  GlobalFooterLanguage,
  GlobalFooterColumns,
  GlobalFooterColumn,
  GlobalFooterColumnLink,
  GlobalFooterMiddle,
  GlobalFooterExternalLinks,
  GlobalFooterExternalLink,
  GlobalFooterSocialLinks,
  GlobalFooterSocialLink,
  GlobalFooterLegal,
  GlobalFooterLogo,
  GlobalFooterLegalLinks,
  GlobalFooterLegalLink,
  GlobalFooterCopyright,
  GlobalFooterBackToTop,
} from "@EdisonInternational/sce-ui"
import { Facebook, Instagram, Twitter, Youtube } from "lucide-react"
;<GlobalFooter>
  <GlobalFooterTop>
    <GlobalFooterLanguage
      value="en"
      languages={[
        { code: "en", label: "English" },
        { code: "es", label: "Español" },
      ]}
      onValueChange={() => {}}
    />
    <GlobalFooterColumns>
      <GlobalFooterColumn heading="Residential">
        <GlobalFooterColumnLink href="#">Account & Billing</GlobalFooterColumnLink>
        <GlobalFooterColumnLink href="#">Outage Center</GlobalFooterColumnLink>
      </GlobalFooterColumn>
      <GlobalFooterColumn heading="Business">
        <GlobalFooterColumnLink href="#">Business Rates</GlobalFooterColumnLink>
      </GlobalFooterColumn>
    </GlobalFooterColumns>
  </GlobalFooterTop>
  <GlobalFooterMiddle>
    <GlobalFooterExternalLinks>
      <GlobalFooterExternalLink href="https://edisoninvestor.com">
        Edison International
      </GlobalFooterExternalLink>
    </GlobalFooterExternalLinks>
    <GlobalFooterSocialLinks>
      <GlobalFooterSocialLink href="#" aria-label="Facebook">
        <Facebook className="h-5 w-5" />
      </GlobalFooterSocialLink>
      <GlobalFooterSocialLink href="#" aria-label="Instagram">
        <Instagram className="h-5 w-5" />
      </GlobalFooterSocialLink>
    </GlobalFooterSocialLinks>
  </GlobalFooterMiddle>
  <GlobalFooterLegal>
    <GlobalFooterLogo />
    <GlobalFooterLegalLinks>
      <GlobalFooterLegalLink href="#">Privacy Notice</GlobalFooterLegalLink>
      <GlobalFooterLegalLink href="#">Terms of Use</GlobalFooterLegalLink>
    </GlobalFooterLegalLinks>
    <GlobalFooterCopyright>© 2026 Southern California Edison.</GlobalFooterCopyright>
  </GlobalFooterLegal>
  <GlobalFooterBackToTop />
</GlobalFooter>
```

Use `lucide-react` for social icons.

---

## Responsive Layouts

The `Grid` component does NOT support responsive breakpoints. Use Tailwind directly:

```tsx
{
  /* 1 column on mobile, 3 on desktop */
}
;<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
  <Card>...</Card>
  <Card>...</Card>
  <Card>...</Card>
</div>
```

---

## Page Template

A typical dashboard page:

```tsx
import {
  GlobalHeader,
  GlobalHeaderLogo,
  GlobalHeaderNav,
  GlobalHeaderNavItem,
  GlobalHeaderActions,
  GlobalHeaderSearch,
  GlobalHeaderAvatar,
  Banner,
  BannerContent,
  BannerTitle,
  BannerDescription,
  Card,
  CardHeader,
  CardTitle,
  CardContent,
  Button,
  GlobalFooter,
  GlobalFooterLegal,
  GlobalFooterLogo,
  GlobalFooterCopyright,
  GlobalFooterBackToTop,
} from "@EdisonInternational/sce-ui"

export function DashboardPage() {
  return (
    <div className="min-h-screen flex flex-col bg-gray-50">
      <GlobalHeader variant="solid">
        <GlobalHeaderLogo elevated href="/" />
        <GlobalHeaderNav>
          <GlobalHeaderNavItem href="/dashboard" selected>
            Dashboard
          </GlobalHeaderNavItem>
        </GlobalHeaderNav>
        <GlobalHeaderActions>
          <GlobalHeaderSearch />
          <GlobalHeaderAvatar />
        </GlobalHeaderActions>
      </GlobalHeader>

      <main className="flex-1 mx-auto w-full max-w-7xl px-4 py-8 space-y-8">
        <Banner variant="gradient" size="lg">
          <BannerContent>
            <BannerTitle>Welcome back</BannerTitle>
            <BannerDescription>Here's your account summary.</BannerDescription>
          </BannerContent>
        </Banner>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <Card>
            <CardHeader>
              <CardTitle>Balance</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-2xl font-bold">$142.50</p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle>Usage</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-2xl font-bold">847 kWh</p>
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <CardTitle>Next Bill</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-2xl font-bold">May 15</p>
            </CardContent>
          </Card>
        </div>

        <Button variant="default" size="lg">
          Pay Now
        </Button>
      </main>

      <GlobalFooter>
        <GlobalFooterLegal>
          <GlobalFooterLogo />
          <GlobalFooterCopyright>© 2026 Southern California Edison.</GlobalFooterCopyright>
        </GlobalFooterLegal>
        <GlobalFooterBackToTop />
      </GlobalFooter>
    </div>
  )
}
```

---

## Things That Do NOT Exist

Do NOT invent these — they are NOT in sce-ui:

- ❌ `Hero`, `HeroBanner`, `HeroSection` — use `Banner` for inline messages or a background-image div with transparent header
- ❌ `Sidebar`, `SideNav` — compose with Tailwind flex layout
- ❌ `DataTable` — use `Table` + `@tanstack/react-table`
- ❌ `Grid` with responsive props — use Tailwind grid classes
- ❌ `Navbar` — use `GlobalHeader`
- ❌ `Footer` — use `GlobalFooter`
- ❌ `Container` with `maxWidth` prop — use Tailwind `max-w-7xl mx-auto px-4`
- ❌ `Form` component — use standard `<form>` with sce-ui inputs
- ❌ `Modal` — use `Dialog`
