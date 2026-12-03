# 13. Laws for selling products

A company that makes and sells machines must follow several laws on product safety, radio, electricity and how it sells. If not, you may be unable to sell, have to recall products, or be fined. Before you start selling, list which laws apply to your product.

The example company's product is a device like this.

| Part | Details |
| --- | --- |
| Main unit | Sensors and a microcontroller, running on a 12 V battery |
| Communication | Sends data over Wi-Fi or a mobile network |
| Power | Charges the battery with an AC adapter plugged into a household socket |
| Customers | Farms (companies and individual farmers). Also takes orders online |

## Product safety: the Product Liability Act (PL Act)

Under the **Product Liability Act** (PL Act), if a **defect** in a product causes damage to a person's life, body or other property, the maker pays damages even without intent or negligence.

| Defect | Example |
| --- | --- |
| Manufacturing defect | A solder joint came off, shorted and caught fire |
| Design defect | The design let rain in and leak electricity |
| Warning defect | It didn't say "don't put the battery in a sealed box" |

- The maker, the importer and anyone who sells it under their own name are liable
- Claims are no longer possible 3 years after learning of the damage and who is liable (5 years for life and body), or 10 years after delivery
- If only **the product itself** breaks (no other damage), it is a matter for the contract warranty (below), not the PL Act

Prepare in this order: reduce dangers by design → warn about dangers you can't remove → set up accident records and a recall procedure → take out PL insurance (Chapter 11).

## Radio: the Radio Act and giteki

Devices that use radio (Wi-Fi, Bluetooth, LoRa, mobile networks) cannot be used in Japan unless they have **giteki** (technical conformity certification) under the **Radio Act**.

![The giteki mark](images/giteki.jpg)

- If you use a certified **radio module** (component) and build it in unchanged, the product often needs no separate certification. Check the module's number and show it in the manual or on the unit
- Changing the antenna or output power voids the certification
- Foreign development boards (without giteki) can be used for testing for up to 180 days if notified (**special rule for uncertified equipment**). They cannot be used in products you sell
- To use a mobile network, sign up with an IoT SIM company

## Electricity: the Electrical Appliances and Materials Safety Act (PSE)

Electrical products plugged into a household socket (100 V AC) cannot be sold without the **PSE mark** under the **Electrical Appliances and Materials Safety Act**.

![PSE marks (top: specified electrical appliances, bottom: others)](images/pse-marks.jpg)

| Item | Treatment |
| --- | --- |
| AC adapter | Specified electrical appliance (diamond PSE). Use a commercial product with PSE |
| Lithium-ion battery (meeting set conditions) | Electrical appliance (round PSE) |
| Main unit running only on a 12 V battery | Usually not an electrical appliance |
| Making a unit that plugs straight into a socket yourself | If it is an electrical appliance, you need notification, testing and the PSE mark |

- Using a PSE-marked AC adapter and battery often means the main unit need not be an electrical appliance
- Even when building with imported parts, the selling company is responsible for the PSE mark

## Laws on how you sell

| Law | Covers | Example company |
| --- | --- | --- |
| **Act on Specified Commercial Transactions** | Display and cancellation rules when selling to the public (consumers) online, by phone or door to door | If selling to individuals online, show company name, address, phone, price, shipping and return rules on the site. Farms buying for business are excluded |
| **Act against Misleading Representations** | No ads that make things look better than they are | Don't write unproven effects like "birds stop coming 100%". Say where numbers were measured |
| Consumer Contract Act | No promises one-sidedly unfair to the public | "No liability in any case whatsoever" is void |
| **Subcontract Act** (now the SME Fair Transactions Act) | Rules when big companies order manufacturing from small ones | If you are the small company ordered by a big one, you can refuse late payment and price cuts |
| Act on the Protection of Personal Information | Handle customers' names, contacts and data properly | State what it is used for and don't pass it on without consent |

## Warranty and returns

- In the sales contract, set the **warranty** (period of free repair, e.g. 1 year) and **returns** (e.g. returnable within 30 days), and put them in writing or on the website
- If you don't, you carry the Civil Code's **liability for non-conformity** (repair, replacement, price cut or cancellation if the item differs from what was promised) if told within 1 year of the buyer learning of it
- Between companies, the Commercial Code requires the buyer to inspect on receipt and report defects promptly

## Manuals and warnings

- Write dangerous uses and what happens, in three levels: **danger, warning, caution**
- Explain installation, battery replacement, cleaning and disposal
- Also label the unit with the company name, model, date of manufacture and power ratings
- Record accidents, and if they repeat with the same product, consider a recall. For consumer products, serious accidents must be reported to the government

## Laws for particular products

Depending on the product, other laws apply too. For a farm device like the example company's, check things like these.

| What to check | Example laws |
| --- | --- |
| Not injuring animals; not catching wild birds | Wildlife Protection and Hunting Act, Act on Welfare and Management of Animals |
| If it releases chemicals or water, no harm to cows, feed or milk | Agricultural Chemicals Act, Feed Safety Act, Food Sanitation Act (depending on what is used) |
| Loud sounds and lights | Consideration for neighbours (local noise rules) |
| Selling abroad | That country's radio certification and safety standards (Chapter 15) |

## Checklist before selling

| Check | Example company |
| --- | --- |
| Listed the product's dangers and reduced them by design | Waterproof box, fuse, battery temperature monitoring |
| The radio module has giteki | Wrote the giteki number in the manual |
| The AC adapter and battery have PSE | Uses commercial PSE products |
| The manual has warnings, installation and disposal | Done |
| Warranty and returns are set | 1-year warranty, 30-day return guarantee |
| Effect numbers in ads are checked | States the farms and periods tested |
| Has PL insurance | Yes (Chapter 11) |
| Decided how to record accidents and faults | Recorded by product serial number |

## Summary

- If a product defect causes damage, the maker pays even without negligence (PL Act)
- For radio, use modules with giteki. Don't change antennas or output
- Things plugged into sockets need PSE. Using commercial PSE-marked AC adapters and batteries makes it easier
- Selling to the public online needs Specified Commercial Transactions Act displays. Ads use only checked numbers
- Decide warranty, returns and manuals before selling

## Exercises

```quiz
Q: Which law says a maker pays for damage caused by a product defect even without negligence?
A: Product Liability Act | PL Act | product liability law
E: Claims are no longer possible 10 years after delivery.

Q: What is the certification that a radio device meets the Radio Act standards usually called?
A: giteki | technical conformity certification | technical conformity
E: Build in a giteki-certified module unchanged.

Q: What mark is needed on electrical products plugged into a socket?
A: PSE | PSE mark
E: AC adapters are specified electrical appliances (diamond PSE).

Q: Which law sets the display of company name, address, return rules etc. when selling to the public online?
A: Act on Specified Commercial Transactions | Specified Commercial Transactions Act | tokushoho
E: Selling to businesses buying for work is excluded.

Q: What is the responsibility to repair or replace when you hand over something different from what was promised?
A: liability for non-conformity | non-conformity liability | contract non-conformity liability
E: It is a Civil Code rule; set the warranty period and contents in the sales contract.
```
