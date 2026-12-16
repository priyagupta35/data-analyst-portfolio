let
    Source = Csv.Document(
        File.Contents("C:\\YOUR_PROJECT_PATH\\data\\processed\\customers_clean.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders,{
        {"customer_id", type text},
        {"senior_citizen", Int64.Type},
        {"tenure", Int64.Type},
        {"monthly_charges", Currency.Type},
        {"total_charges", Currency.Type},
        {"churn", Int64.Type},
        {"monthly_charge_exposure", Currency.Type}
    })
in
    ChangedTypes
