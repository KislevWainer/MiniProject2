from fingers_erp import calc_mean_erp

fingers_erp_mean = calc_mean_erp(
    "events_file_ordered.csv",
    "brain_data_channel_one.csv"
)

print(fingers_erp_mean.shape)
