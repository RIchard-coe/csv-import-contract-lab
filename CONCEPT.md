# Research concept: test your importer's header policy

**Not built, not for sale.** This is a question for developers maintaining a Python CSV importer, not a product announcement. The current fixture lab and its existing license remain free.

## The possible gap

Trimming or case-normalizing headers can create collisions: `Name` and ` name ` may become the same key. Whether to reject, rename or preserve those columns is an application decision. A generic validator's defaults may differ from your own importer's contract.

A possible separate, fixed-scope download would combine:

- A manifest declaring your intended normalization and collision policy.
- Synthetic cases and a small adapter to your existing importer.
- An expected-versus-actual report suitable for your existing test workflow.

No hosted data upload, customer datasets, custom integration, security certification or ongoing compatibility promise is proposed. There is no price, checkout, delivery date or commitment to build it.

## You may not need another tool

[Python's csv module](https://docs.python.org/3/library/csv.html), hand-written tests and this lab may already suffice. [Frictionless](https://framework.frictionlessdata.io/docs/guides/validating-data.html) provides existing validation and structured errors. If those solve your problem, that is useful feedback—not a reason to buy something else.

The hypothesis is about reducing the work of testing *your importer against your chosen policy*, not selling more random rows or replacing mature validators. It is unvalidated.

## Optional feedback

Use the **Header-policy concept feedback** issue template only if you want to discuss this concept. Public, synthetic examples only; never upload customer data, secrets or confidential code.

1. What importer do you maintain, and what exact regression do your current tests miss?
2. Which existing free approach did you try, and what remains awkward?
3. Would the manifest/adapter/report approach remove meaningful work? Why, or why not?
4. Would you evaluate a separately paid, fixed-scope version if a demonstration matched your needs? “No” or “the free lab is enough” is equally useful. No purchase or personal contact details are requested.

Interest is not an order, a promised delivery, or evidence of a price anyone will pay. Ordinary bug reports and free-resource feedback remain welcome through the existing template.
