# Teacher Notes — Cookie Order

> Family 180 · UML-Based Class Implementation · Assessment 01 · Difficulty 3/5 · ~25 minutes

## Learning Objective

Students **read a published UML class diagram as the implementation contract
and implement the classes it specifies**, including class names, typed
attributes, constructor parameter order, method signatures, and the published
relationship.

This is a **Band 2** assessment (`OOP_ASSESSMENT_PROGRESSION.md`): the design
is given and the student owns the code. One primary objective only —
translating a diagram into Python. Behavior design, relationship *design*,
inheritance, encapsulation, and diagram authoring are deliberately **not**
part of this assessment (see Provenance).

## What Is Supplied vs What the Student Writes

| Supplied in `problem.md` / `starter.py` | Written by the student |
|---|---|
| The Mermaid class diagram — class names, attributes, data types, constructors and parameter order, method signatures, one association | `class Cookie` and `class Order`, each with its class docstring |
| Behavior for the three methods (`Required Methods`) | `Cookie.__init__(self, flavor, price)` and `Cookie.describe(self)` |
| The scenario, constraints, worked example, explanation, hint | `Order.__init__(self, buyer)`, `Order.add_cookie(self, cookie)`, `Order.total(self)` |
| `starter.py`: a module docstring and a one-line pointer comment | Everything else in the submitted file |

`starter.py` contains **no** class, constructor, attribute, or method stub.
The structure exists only in the diagram, so a submission cannot be graded on
structure the student did not have to write.

## Expected Behavior — published verbatim in `problem.md`

- `Cookie.describe()` returns the flavor, the text ` costs `, and the price
  exactly as Python shows the number — `Cookie("Choco Chip", 12.5)` returns
  `Choco Chip costs 12.5`.
- `Order.add_cookie(cookie)` appends the **same object** it was given, keeps
  insertion order, and returns nothing. Copying the cookie is a different
  design and fails a test on purpose.
- `Order.total()` returns the sum of every cookie's `price`; an order with no
  cookies totals `0.0`.
- Every order starts with its **own** empty `cookies` list.
- Nothing prints; nothing outside the two objects is touched.

**Expected values:** `Choco Chip costs 12.5`, `Oatmeal Raisin costs 10.0`,
`Sugar Cookie costs 8.0`, the example total `22.5`, the three-cookie total
`30.5`, the empty total `0.0`. All verified in CPython against the shipped
`solution.py`; float-to-text and the injected Brython run are recorded in the
closeout report.

## The eight tests (equal weight)

1. `test_both_required_classes_exist` — both published classes are classes.
2. `test_positional_construction_matches_the_diagram` — the diagram's
   parameter order is honored (`flavor` first, `price` second; `buyer`).
3. `test_attributes_start_with_the_published_values` — the four attributes
   start with their published values, and two orders never share a list.
4. `test_attribute_value_types_match_the_diagram` — `String`, `Float`,
   `String`, `list` as published.
5. `test_required_methods_exist_and_accept_their_arguments` — the three
   methods exist, are callable, take the published arguments, `total()` of a
   fresh order is `0.0`, `add_cookie` returns nothing, `describe()` returns
   text.
6. `test_describe_returns_the_published_label` — three published labels.
7. `test_add_cookie_stores_the_same_cookie_object` — the association holds
   the very objects it was given, in order (`assertIs`).
8. `test_total_sums_every_cookie_in_the_order` — `30.5` for three cookies,
   plus the **unpublished input** (an order nobody added to) returning the
   published `0.0`.

Structure assertions are legal here: SPEC-005 §4 allows `hasattr` /
`issubclass`-style checks only when the statement, the UML, or the starter
publishes that structure — and the diagram publishes every name these tests
touch. No test uses `inspect`, `ast`, `tokenize`, `getsource`, or any source
introspection.

## Mutation matrix (14 variants, CPython)

Reference: 8/8 pass. Every variant fails at least one test; the attribution
below is by failing test name, not by total:

| Variant | Failing test(s) |
|---|---|
| unfilled starter | suite-level import failure (no class to import) |
| `wrong_class_name` (`Biscuit`) | suite-level import failure |
| `missing_required_class` (Order removed) | suite-level import failure |
| `renamed_attribute` (`flavor` → `taste`) | tests 2, 3, 4 — construction, published values, types |
| `constructor_param_order` (parameters swapped) | 6 of 8 — every test that reads a value |
| `wrong_initial_value` (`cookies = {}`) | tests 3, 4, 5, 7, 8 |
| `missing_required_method` (`describe` removed) | tests 5, 6 |
| `wrong_method_name` (`total` → `sum_prices`) | tests 5, 8 |
| `incorrect_return_value` (label = flavor only) | test 6 |
| `relationship_not_stored` (no-op) | tests 7, 8 |
| `related_object_copied` (copies the object) | **test 7 only** — the identity assertion alone catches it |
| `relationship_replaced_not_appended` | tests 7, 8 |
| `describe_fixed_decimals` (`:.2f`) | test 6 |
| `add_only_first_cookie` (over-guarded append) | tests 7, 8 |

**Not test-visible by construction — reported, not forced:** the
"structure supplied in the starter" case cannot fail any test, because a
submission containing the structure and the correct bodies behaves exactly
like one whose structure came from the student. Demonstrated: a
skeleton-supplied file with filled bodies runs this suite **8/8 OK**, while
the same skeleton with empty bodies fails 7 of 8. The guard for that case is
the review rule, not a test — `starter.py` is a module docstring plus a
one-line pointer comment, verified by inspection.

## Provenance (SG 15 Annex C)

Source: `references/SG 15 - Fundamentals of Software Development Life Cycle
(SDLC).md`. Read in full during this authoring pass. Key lines:

| Source content | Line(s) |
|---|---|
| Cookie Ordering App, Terms of Reference | 147–153 |
| Buyer features: view flavors/prices, add to cart, review order summary, checkout | 156–161 |
| Buyer scope list: add cookies to a cart and view totals | 172–174 |
| Owner scope list: show order detail and who ordered it | 181 |
| Buyer user stories (view flavors/prices; customize toppings and quantities) | 230, 232 |
| Owner user stories (add/update cookies; view customer order summaries) | 244–250 |
| `**Class Diagram:**` heading | 399 |
| Students' task: *create* the class diagram | 401 |
| Reminders / naming conventions (capitalized class names, camelBack attributes, lowercase method names, nouns and verbs, short descriptive names, check relationships, attribute data types) | 403 |
| Blank drawing space | 406–407 |
| Rubric row: "complete and accurate class diagram showing relationships, attributes, and methods… Proper UML conventions are used" (4 pts) | 456 |
| Version 2 rubric: class diagram accuracy/structure levels | 466 |
| SDLC phase 4: "Implementation (Coding) Translate design into working code" | 79 |

**Retained from SG 15:**

- the Cookie Ordering App context and its buyer/owner framing (lines 147–153,
  168–186);
- the order-plus-cookies shape the buyer scope describes — "adding cookies to
  a cart and viewing totals" (line 173) and "view customer order summaries"
  (line 250);
- every naming convention used by the diagram (line 403): capitalized class
  names (`Cookie`, `Order`), lower camelCase attributes (`flavor`, `price`,
  `buyer`, `cookies`), lowercase snake_case method names (`describe`,
  `add_cookie`, `total`), nouns for classes and attributes, verbs for methods,
  short descriptive names, and attribute data types in the diagram;
- "Check relationships between classes" (line 403) — the reason this problem
  has exactly one association;
- the SDLC's own design-to-code translation (line 79), which is the
  justification for the direction of this adaptation.

**PyPractical extensions (nothing below is in SG 15):**

- **The class diagram itself.** SG 15 supplies no diagram, no class names, no
  attributes, no data types, no methods, and no relationships — students
  create all of them (line 401). Every name, type, signature, and the
  `Order --> Cookie` association in this problem is authored by PyPractical.
- **The two classes.** `Cookie` and `Order` are invented for this assessment;
  SG 15 never names a class (verified: the guide contains no proposed class
  name).
- **All behavior**: `describe()`, `add_cookie()`, `total()`, the `0.0` empty
  total, object-identity storage, and per-order list independence. The guide
  specifies no method behavior at all.
- **The reversal of direction.** SG 15 asks students to *draw* a diagram and
  grades it with a human rubric (line 456); this assessment *supplies* the
  diagram and grades the code. This is the Band 2 PyPractical extension the
  progression records as such.
- Equal-weight `unittest` scoring with a percentage score, replacing the
  4-point rubric row.

**Removed or deliberately excluded:**

- **Multiplicity, visibility, and inheritance.** SG 15 never mentions them
  (`multiplicity`, `associat*`, `inherit*`, `visibility`, `private`,
  `protected` → 0 occurrences in the whole guide; `parent class` appears once,
  at line 403, as a deduplication hint). This problem therefore publishes no
  `-`/`+` markers, no `1`/`*` ends, and no superclass.
- Wireframes (lines 353–397), user stories (222–256), the SDLC-model choice
  (409–443), group work (line 82), and the rubric itself — all human-judged
  and all left as the human-reviewed design activity they are.
- Diagram-quality judgments ("proper UML conventions", "don't overload a
  class", noun/verb naming) — not machine-checkable.

**SG 15 Annex C as originally assigned remains a human-reviewed design
activity.** This problem is the automated PyPractical adaptation of it; the
two are recorded separately in `OOP_ASSESSMENT_PROGRESSION.md` (§8 delivery
mode and §9 provenance).

**Disclosed, not fixed:** the k-upp LMS renders Mermaid only in
`material_markdown` activities; `code_py` instructions are emitted as plain
`pre-wrap` text (`k-upp-lms` skill; `43-oop-class-spec.md` §2). Per the
owner's instruction this pass performed **no** presentation-feasibility
investigation and made no LMS change — Mermaid rendering in the Markdown
problem view is assumed supported. The owner will verify the rendered
activity by hand when it is entered.

## Common Student Mistakes

- Swapping the constructor parameters (`__init__(self, price, flavor)`), so
  the flavor holds a number.
- Naming the class `Cookie` but the attribute `taste` (or `name`) instead of
  the published `flavor`.
- Forgetting `Order.cookies = []`, so `total()` and the list assertions fail.
- Giving both orders the same list (`self.cookies = shared`), so orders share
  state.
- `add_cookie` building `Cookie(cookie.flavor, cookie.price)` — a copy —
  instead of storing the object; identity, not value, is graded.
- `add_cookie` returning the list (or the cookie) instead of nothing.
- `total()` adding `1` per cookie, or summing `str(price)` values.
- `describe()` formatting the price to two decimals (`12.50`), which is not
  what the published label says.
- Reimplementing the design in prose — writing their own class spec instead
  of following the diagram — and drifting from the published names.
- Printing from a method instead of returning the value.

## Assessment Type and Band Justification

**Band 2 — create concrete classes from UML specifications.** The design is
given; the student owns every class. This is *not* Family 030: Family 030's
objective is designing classes that collaborate **through a provided helper**,
its starters hand over both class skeletons with every signature, and its
tests grade behavior only. This assessment supplies no helper, supplies no
skeleton, and grades structure the student must derive from the diagram.

## Evidence and Status

- Shipped CPython suite, mutation matrix, Gate P / Gate R / Gate ALL,
  `run_all_tests.sh`, verifier self-tests, documentation lint, and the
  injected Brython probes are recorded in the implementation closeout report.
- `classroom_tested: false` — no classroom run has occurred.
- **No logged-in LMS activity has been performed for this assessment.** The
  owner manually verifies every activity in the actual K-Upp LMS as it is
  entered; no such test is claimed here.
