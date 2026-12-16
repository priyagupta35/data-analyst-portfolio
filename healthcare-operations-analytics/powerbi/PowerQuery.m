let
    Source = Csv.Document(
        File.Contents("C:\\YOUR_PROJECT_PATH\\data\\processed\\appointments_clean.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders,{
        {"appointment_id", Int64.Type},
        {"patient_id", type number},
        {"scheduled_at", type datetimezone},
        {"appointment_at", type datetimezone},
        {"age", Int64.Type},
        {"no_show", Int64.Type},
        {"lead_time_days", Int64.Type},
        {"sms_received", Int64.Type}
    })
in
    ChangedTypes
