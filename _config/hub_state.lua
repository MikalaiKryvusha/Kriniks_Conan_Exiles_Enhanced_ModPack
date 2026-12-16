-- On-demand developer remote probe. Report the visible page and authoritative unspent points together.
local result = {}
local ps = FindFirstOf("BP_ProgressionSystem_C")
if ps and ps:IsValid() then result[1] = "free=" .. tostring(ps.AttributePointsUndistributed) end
for _, cls in ipairs({"W_FeatWindow_C", "W_Attributes_C"}) do
    local count = 0
    for _, win in ipairs(FindAllOf(cls) or {}) do
        if win:IsValid() and not win:GetFullName():find("Default__", 1, true) and win:IsInViewport() then
            local visibility = win:GetVisibility()
            local opacity = win:GetRenderOpacity()
            if (visibility == 0 or visibility == 4) and opacity > 0 and win:GetIsEnabled() then
                count = count + 1
                result[#result + 1] = win:GetFName():ToString()
                if cls == "W_FeatWindow_C" and win.FeatNameView:IsValid() then
                    result[#result + 1] = win.FeatNameView:GetText():ToString()
                end
            end
        end
    end
    result[#result + 1] = cls .. "=" .. count
end
return table.concat(result, " ")
